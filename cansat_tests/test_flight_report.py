"""
Tests for the flight report with the fast files (cansat/tools/flight_report.py)
================================================================================

Since flight code 2026-11-28 the SD card also holds versnelling_NNN.csv (every
sample of the accelerometer) and hoogte_NNN.csv (the altitude 20 times per
second). These tests check that the report reads them right, against a known
truth:

  1. The practice flight of tools/gen_test_csv.py --vlucht: the motor pushes
     10 g for 1.5 s with 85 Hz vibration, 140 Hz after the motor, 2.5 Hz under
     the parachute, a landing of about 44 g (the sensor stops at 16 g).
  2. Without the fast files the report is exactly the report of before.
  3. Broken or wrong fast files: a cut-off last line, a file of another
     flight, only the altitude file.
  4. Optional: the files that the real flight code wrote in the computer
     simulation (cansat_tests/vluchtcode_sim, run_tests.py first): a world
     with a 16.3 g motor, a parachute shock of 9 g for 30 ms, a landing of 22 g.

Run:   python cansat_tests/test_flight_report.py
       python cansat_tests/test_flight_report.py --sim cansat_tests/vluchtcode_sim/build/out
"""

import argparse
import filecmp
import os
import re
import shutil
import subprocess
import sys
import tempfile
import types

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(HERE, "..", "cansat", "tools")
sys.path.insert(0, TOOLS)

import flight_report as FR  # noqa: E402

FAILS, N = [], [0]
TMP = tempfile.mkdtemp(prefix="cansat_report_")


def check(name, cond, info=""):
    N[0] += 1
    print(("  ok   " if cond else "  FAIL ") + name + (f"   [{info}]" if info != "" else ""))
    if not cond:
        FAILS.append(name)


def gen(folder, name="oefenvlucht.csv", *flags):
    os.makedirs(folder, exist_ok=True)
    out = os.path.join(folder, name)
    subprocess.check_call([sys.executable, os.path.join(TOOLS, "gen_test_csv.py"), out,
                           "--vlucht", *flags], stdout=subprocess.DEVNULL)
    return out


def report(src, **kw):
    args = types.SimpleNamespace(team="", radio=[], acc=None, alt=None, no_fast=False,
                                 sea_level=1013.25)
    for k, v in kw.items():
        setattr(args, k, v)
    out, folder, fl, rep = FR.build(args, src)
    nums = {(s, n): v for s, n, v in rep.numbers}
    html = open(out, encoding="utf-8").read()
    return nums, html, folder, rep


def val(nums, section, name):
    v = nums.get((section, name), "")
    m = re.search(r"-?\d+(\.\d+)?", v.replace("−", "-"))
    return float(m.group(0)) if m else float("nan")


S1, S2 = "Every sample: shocks and forces", "Every sample: frequencies"


def test_practice():
    print("--- practice flight (gen_test_csv --vlucht)")
    src = gen(os.path.join(TMP, "practice"))
    acc, alt = FR.fast_paths(src)
    check("gen_test_csv writes the two fast files next to it",
          os.path.isfile(acc) and os.path.isfile(alt), (acc, alt))
    head = open(acc).readline().strip()
    check("the fast file has the header of the flight code", head == "t_ms,ax_g,ay_g,az_g,filled", head)
    nums, html, folder, rep = report(src)
    figs = os.listdir(os.path.join(folder, "figures"))
    check("three new figures (17, 18, 19)", all(f in figs for f in (
        "17_fast_acceleration.png", "18_spectrogram.png", "19_altitude_fast.png")), sorted(figs))
    check("two new sections in the report", "id='fastforces'" in html and "id='fastvib'" in html)
    push = val(nums, S1, "Motor: push without the vibration")
    check("motor: push without the vibration 10.0 g (truth 10 g)", abs(push - 10.0) < 0.2, push)
    vib = val(nums, S1, "Motor: vibration on top of it")
    check("motor: vibration on top ± 1.2 g (truth 1.2 g at 85 Hz, + noise)", 1.1 < vib < 1.45, vib)
    pk = val(nums, S1, "The motor (launch): peak (every sample)")
    check("motor: peak 11.2 g = push + vibration, the same as the main file",
          abs(pk - 11.2) < 0.2 and abs(val(nums, S1, "The motor (launch): peak (main file)") - pk) < 0.1, pk)
    w = val(nums, S1, "The motor (launch): duration")
    check("motor: 1.5 s", abs(w - 1.5) < 0.08, w)
    dva, dvb = (val(nums, S1, "The motor (launch): speed change, accelerometer"),
                val(nums, S1, "The motor (launch): speed change, barometer"))
    check("motor: speed after the motor, accelerometer and barometer agree (truth 132 m/s)",
          abs(dva - 132.4) < 6 and abs(dvb - 132.4) < 8, (dva, dvb))
    sh = val(nums, S1, "A short shock near the apogee: peak (every sample)")
    shw = val(nums, S1, "A short shock near the apogee: duration")
    check("the ejection (4 g, 12 ms) is found apart from the parachute", abs(sh - 4.0) < 0.5 and 6 <= shw <= 16, (sh, shw))
    cp, cw = (val(nums, S1, "The parachute opens: peak (every sample)"),
              val(nums, S1, "The parachute opens: duration"))
    check("parachute: a longer shock (100-400 ms), about 4 g", 3 < cp < 6 and 100 < cw < 400, (cp, cw))
    ca, cb = (val(nums, S1, "The parachute opens: speed change, accelerometer"),
              val(nums, S1, "The parachute opens: speed change, barometer"))
    check("parachute: speed change, the two sensors agree within 25 %", abs(ca - cb) < 0.25 * cb and ca > 5, (ca, cb))
    lp = nums.get((S1, "The landing: peak (every sample)"), "")
    check("landing: at the sensor limit, shown with ≥", lp.startswith("≥") and 15.9 <= val(nums, S1, "The landing: peak (every sample)") < 16.5, lp)
    est = val(nums, S1, "Landing: real peak, estimated")
    check("landing: real peak estimated from the barometer (truth 44 g)", 34 < est < 54, est)
    lb = val(nums, S1, "The landing: speed change, barometer")
    check("landing: the barometer sees the descent speed (8.5 m/s)", abs(lb - 8.5) < 0.8, lb)
    pad = nums.get((S1, "On the pad (must be 1.000 g)"), "")
    check("on the pad 1.000 g", pad.startswith("1.00") or pad.startswith("0.99"), pad)
    for ph, hz in (("ascent: the motor", 85), ("ascent: after the motor", 140),
                   ("descent under the parachute", 2.5)):
        got = nums.get((S2, f"{ph}: strongest frequencies, every sample"), "")
        first = val(nums, S2, f"{ph}: strongest frequencies, every sample")
        check(f"spectrum {ph}: strongest {hz} Hz, the same as the flight computer",
              abs(first - hz) < 0.6 and nums.get((S2, f"{ph}: the same")) == "yes", got)
    ap = nums.get(("Every sample: altitude", "Apogee (20 per second)"), "")
    check("altitude file: apogee 955 m (+-3)", abs(val(nums, "Every sample: altitude", "Apogee (20 per second)") - 955) < 3, ap)
    q = {n: v for (s, n), v in nums.items() if s == "Data quality"}
    check("data quality: 416.0 samples per second, no gaps, starts 22 s before the launch",
          "416.0 per second" in q.get("Fast acceleration file", "") and "(0 gaps)" in q.get("…longest gap", "")
          and q.get("…starts before the launch") == "22 s", q.get("Fast acceleration file"))
    return src


def test_without(src_with):
    print("--- without the fast files: the report of before")
    folder = os.path.join(TMP, "without")
    os.makedirs(folder, exist_ok=True)
    src = os.path.join(folder, "oefenvlucht.csv")
    shutil.copy(src_with, src)
    nums, html, rfolder, rep = report(src)
    check("no fast sections, no fast numbers", "fastforces" not in html and
          not any(s.startswith("Every sample") for s, _ in nums), [s for s, _ in nums if "Every" in s][:2])
    check("no fast rows in the data quality", not any("Fast" in n and s == "Data quality" for s, n in nums))
    figs = sorted(os.listdir(os.path.join(rfolder, "figures")))
    check("the same 15 figures as before", len(figs) == 15 and figs[-1] == "15_ground_track.png", figs[-3:])
    nums2, html2, f2, _ = report(src_with, no_fast=True)
    same_png = all(filecmp.cmp(os.path.join(rfolder, "figures", f), os.path.join(f2, "figures", f), shallow=False)
                   for f in figs)
    check("--no-fast gives the same report as no fast files", nums == nums2 and same_png)
    strip = lambda h: re.sub(r"\d{2} \w+ \d{4}, \d{2}:\d{2}", "", h).replace(os.path.basename(f2), "")
    check("…the same page (apart from the date)", strip(html) == strip(html2).replace(os.path.basename(rfolder), ""))


def test_broken(src_with):
    print("--- broken and wrong fast files")
    folder = os.path.join(TMP, "broken")
    os.makedirs(folder, exist_ok=True)
    src = os.path.join(folder, "cansat27_004.csv")
    shutil.copy(src_with, src)
    acc0, alt0 = FR.fast_paths(src_with)
    acc, alt = FR.fast_paths(src)
    check("cansat27_004.csv → versnelling_004.csv, hoogte_004.csv",
          os.path.basename(acc) == "versnelling_004.csv" and os.path.basename(alt) == "hoogte_004.csv")
    lines = open(acc0, newline="").read().split("\r\n")
    cut = len(lines) * 2 // 3                       # a write error: the file stops in the middle of a line
    open(acc, "w", newline="").write("\r\n".join(lines[:cut]) + "\r\n" + lines[cut][:9])
    shutil.copy(alt0, alt)
    nums, html, f, rep = report(src)
    q = {n: v for (s, n), v in nums.items() if s == "Data quality"}
    check("a cut-off last line is left out and counted", q.get("…broken lines left out") == "1", q.get("…broken lines left out"))
    check("the report still has the motor and the parachute", "fastforces" in html and
          val(nums, S1, "Motor: push without the vibration") > 9)
    os.remove(acc)
    nums, html, f, rep = report(src)
    check("only the altitude file: the altitude section, no spectrogram", "fastforces" in html and
          "fastvib" not in html and "Every sample: altitude" in {s for s, _ in nums})
    # a fast file of another flight (the times do not fit)
    other = gen(os.path.join(TMP, "other"), "cansat27_009.csv")
    oacc, oalt = FR.fast_paths(other)
    rows = open(oacc, newline="").read().split("\r\n")
    shifted = [rows[0]] + [re.sub(r"^(\d+)\.", lambda m: f"{int(m.group(1)) + 900000}.", r) for r in rows[1:] if r]
    open(acc, "w", newline="").write("\r\n".join(shifted) + "\r\n")
    os.remove(alt)
    nums, html, f, rep = report(src)
    check("a fast file of another time is left out", "fastforces" not in html)
    open(acc, "w").write("time,x,y,z\n1,2,3,4\n")
    try:
        nums, html, f, rep = report(src)
        check("a file with another header is skipped, no crash", "fastforces" not in html)
    except Exception as e:  # noqa: BLE001
        check("a file with another header is skipped, no crash", False, e)


def test_sim(out):
    print(f"--- files of the real flight code in the simulation ({out})")
    for sc in ("flight", "fast_nofifo", "fast_sdfail", "nolsm"):
        d = os.path.join(out, sc)
        if not os.path.isfile(os.path.join(d, "sd_cansat27_000.csv")):
            print(f"  (no {sc}: run vluchtcode_sim/run_tests.py first)")
            continue
        folder = os.path.join(TMP, "sim_" + sc)
        os.makedirs(folder, exist_ok=True)
        for f in os.listdir(d):
            if f.startswith("sd_"):
                shutil.copy(os.path.join(d, f), os.path.join(folder, f[3:]))
        nums, html, rf, rep = report(os.path.join(folder, "cansat27_000.csv"))
        if sc == "nolsm":
            check("nolsm: only the altitude, apogee 955 m",
                  "fastvib" not in html and abs(val(nums, "Every sample: altitude", "Apogee (20 per second)") - 955) < 10)
            continue
        if sc == "fast_sdfail":
            check("fast_sdfail: the file stops at 150 s: no landing, the rest is there",
                  (S1, "The landing: peak (every sample)") not in nums and val(nums, S1, "The parachute opens: peak (every sample)") > 8)
            continue
        push = nums.get((S1, "Motor: push without the vibration"), "")
        check(f"{sc}: motor at the sensor limit (truth 16.3 g): ≥ 16.0 g", push.startswith("≥") and val(nums, S1, "Motor: push without the vibration") >= 15.8, push)
        pb = val(nums, S1, "Motor: push from the barometer")
        check(f"{sc}: the barometer gives the real push (16.3 g)", abs(pb - 16.3) < 1.2, pb)
        cp, cw = val(nums, S1, "The parachute opens: peak (every sample)"), val(nums, S1, "The parachute opens: duration")
        check(f"{sc}: parachute 9 g for 30 ms", abs(cp - 9.0) < 0.2 and abs(cw - 30) <= 5, (cp, cw))
        ca = val(nums, S1, "The parachute opens: speed change, accelerometer")
        check(f"{sc}: parachute speed change 8 g × 30 ms = 2.4 m/s", abs(ca - 2.35) < 0.4, ca)
        lw = val(nums, S1, "The landing: duration")
        check(f"{sc}: landing ≥ 16 g for 20 ms", nums.get((S1, "The landing: peak (every sample)"), "").startswith("≥") and abs(lw - 20) <= 5, lw)
        mot = nums.get((S2, "ascent: the motor: strongest frequencies, every sample"), "")
        # Z sits at the sensor limit during the motor (16.3 +- 0.3 g): its 140 Hz is cut off
        check(f"{sc}: motor spectrum: 85 Hz (0.2 g, X); 140 Hz of Z lost at the sensor limit",
              mot.startswith("85.") and "140." not in mot, mot)
        co = val(nums, S2, "ascent: after the motor: strongest frequencies, every sample")
        check(f"{sc}: after the motor 140 Hz", abs(co - 140) < 1, co)
        q = {n: v for (s, n), v in nums.items() if s == "Data quality"}
        rate = val(nums, "Data quality", "Fast acceleration file") and float(q["Fast acceleration file"].split("·")[1].split()[0])
        if sc == "flight":
            check("flight: 422.1 samples per second (the sensor's own clock), no gaps",
                  abs(rate - 422.1) < 0.3 and "(0 gaps)" in q.get("…longest gap", ""), q.get("Fast acceleration file"))
        else:
            check("fast_nofifo: the 416 Hz grid, some samples filled in",
                  abs(rate - 416.0) < 1.5 and q.get("…filled in (without the FIFO)", "0.0 %") != "0.0 %", (rate, q.get("…filled in (without the FIFO)")))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sim", default=os.path.join(HERE, "vluchtcode_sim", "build", "out"))
    a = p.parse_args()
    src = test_practice()
    test_without(src)
    test_broken(src)
    if os.path.isdir(a.sim):
        test_sim(a.sim)
    print(f"\n{N[0] - len(FAILS)} of {N[0]} checks passed")
    shutil.rmtree(TMP, ignore_errors=True)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
