"""Tests the flight code (vluchtcode/Cansat2027_teensy) on the computer.

The sketch is compiled with mock libraries (folder mock/) and runs in a
simulated world: a virtual clock, I2C traffic that takes time, a BMP390 that
returns the previous conversion (as Adafruit_BMP3XX does), an LSM6DSO with
its own clock and FIFO, a GPS, a radio and an SD card (with slow writes and
write errors when a scenario asks for it). The real arduinoFFT
library does the FFT. Every scenario has a known truth (a 37 Hz vibration of
0.5 g, a flight to 955 m, a lost GPS fix ...) and the checks compare what the
sketch logged with that truth. That includes the fast files of a flight
(versnelling_NNN.csv, every sample, and hoogte_NNN.csv, 20 per second): their
times, the clipping at 16 g, the parachute shock and the vibration frequencies.

  python run_tests.py <path to arduinoFFT/src> [scenario ...]
  python run_tests.py <path to arduinoFFT/src> --sketch other.ino [scenario ...]

It does not replace a test on the real hardware: the mock sensors behave as
the datasheets and the library sources say, not as measured.
"""
import csv
import math
import os
import subprocess
import sys

import build as builder

here = os.path.dirname(os.path.abspath(__file__))
repo = os.path.dirname(os.path.dirname(here))
args = sys.argv[1:]
if not args:
    sys.exit(__doc__)
fft_src = args.pop(0)
sketch = os.path.join(repo, "vluchtcode", "Cansat2027_teensy", "Cansat2027_teensy.ino")
if "--sketch" in args:
    i = args.index("--sketch")
    sketch = args[i + 1]
    del args[i:i + 2]
only = args
which = "sketch"
if builder.build(sketch, which, fft_src) != 0:
    sys.exit("the sketch does not compile")
DUR = {"slowbus": 40, "slowbus_nofifo": 40, "tone": 40, "sdstall": 40, "fifo_empty": 40, "fifo_tag": 40, "fifo_stops": 90,
       "flight": 520, "nofilter": 520, "spike": 500, "spike1s": 500, "false_then_real": 1420, "slow": 620,
       "gpsloss": 520, "gpsback": 520, "gpssilent": 520, "nobmp": 520, "nolsm": 520, "nosd": 520, "rest": 60,
       "fast_sdslow": 520, "fast_sdfail": 520, "fast_wrap": 520, "fast_nofifo": 520}
FAST = ("versnelling_", "hoogte_")
results = []

def check(name, ok, detail=""):
    results.append(ok)
    print(("  ok   " if ok else "  FAIL ") + name + (f"   [{detail}]" if detail != "" else ""))

def run(sc):
    out = os.path.join(here, "build", "out", sc)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.check_call([os.path.join(here, "build", which), sc, out, str(DUR[sc])])
    st = dict(l.strip().split("=", 1) for l in open(out + "/stats.txt") if "=" in l)
    files, fastp = {}, {}
    for f in sorted(os.listdir(out)):
        if f.startswith("sd_") and f[3:].startswith(FAST):
            fastp[f[3:]] = os.path.join(out, f)           # large: read only when a check needs it
        elif f.startswith("sd_"):
            files[f[3:]] = list(csv.DictReader(open(os.path.join(out, f), newline="")))
    packets = [(float(l.split(";", 1)[0]), l.strip().split(";", 1)[1].split(",")) for l in open(out + "/packets.csv")]
    serial = []
    for l in open(out + "/serial.txt"):
        head, _, rest = l.rstrip("\n").partition(";")
        try:
            serial.append((float(head), rest))
        except ValueError:                      # a line break inside a printed text
            if serial:
                serial.append((serial[-1][0], l.rstrip("\n")))
    buzzer = [(float(l.split(";")[0]), int(l.split(";")[1])) for l in open(out + "/buzzer.txt")]
    st["fast"] = fastp
    return st, files, packets, serial, buzzer

OFF_S = 0.0                                     # the Teensy's clock minus world time (fast_wrap)
def t_of(r): return int(r["millis"]) / 1000.0 - OFF_S
def f(r, c): return float(r[c])
def med(rows, c): 
    v = sorted(f(r, c) for r in rows); return v[len(v) // 2]
def when(serial, text): 
    return [t for t, l in serial if text in l]

def tone_checks(sc):
    st, files, packets, serial, buzzer = run(sc)
    rows = [r for r in files["cansat27_000.csv"] if t_of(r) > (62 if sc == "fifo_stops" else 16)]
    hz, amp, b3, b4 = med(rows, "fft_peak_hz"), med(rows, "fft_peak_amp"), med(rows, "vib_30_60_g"), med(rows, "vib_60_120_g")
    check(f"{sc}: 37 Hz is reported as 37 Hz", abs(hz - 37) < 0.4, hz)
    check(f"{sc}: 0.5 g is reported as 0.5 g", abs(amp - 0.5) < 0.03, amp)
    check(f"{sc}: band 30-60 Hz = 0.354 g (Z), band 60-120 Hz = 0.141 g (X)", abs(b3 - 0.3536) < 0.01 and abs(b4 - 0.1414) < 0.008, (b3, b4))
    others = max(med(rows, c) for c in ("vib_0_10_g", "vib_10_30_g", "vib_120_208_g"))
    check(f"{sc}: the other bands stay below 0.03 g", others < 0.03, others)
    if sc.startswith("slowbus"):
        check(f"{sc}: falls back to 100 kHz and says so", st["wire_clock"] == "100000" and bool(when(serial, "antwoorden niet op de hoge snelheid")), st["wire_clock"])
        lines = [l for t, l in serial if "Controle" in l]
        if sc == "slowbus":
            check(f"{sc}: with the FIFO nothing is lost, no warning", "LET OP" not in lines[-1] and "leesfouten" not in lines[-1], lines[-1])
        else:
            check(f"{sc}: without the FIFO the control line warns that samples are filled in", "LET OP: meer dan 5 % ingevuld" in lines[-1], lines[-1])
    else:
        check(f"{sc}: I2C at 400 kHz", st["wire_clock"] == "400000", st["wire_clock"])
    check(f"{sc}: 34 columns, 19 values per packet", all(len(r) == 34 for r in rows) and all(len(p) == 19 for _, p in packets))
    aud = med(rows, "audio_rms")
    check(f"{sc}: audio RMS 0.020", abs(aud - 0.02) < 0.001, aud)
    fifo_on = bool(when(serial, "FIFO aan"))
    if sc in ("tone", "sdstall"):
        check(f"{sc}: the FIFO is used", fifo_on)
        lines = [l for t, l in serial if "Controle" in l]
        check(f"{sc}: the control line shows the measured rate 422.1", bool(lines) and all("422.1 per seconde" in l or "422.0 per seconde" in l for l in lines[1:]), lines[-1:])
    if sc in ("fifo_empty", "fifo_tag"):
        check(f"{sc}: a FIFO that does not work is switched off at the start", not fifo_on and bool(when(serial, "zonder FIFO")))
        lines = [l for t, l in serial if "Controle" in l]
        check(f"{sc}: polling keeps the 416 Hz grid", all("echt +" in l for l in lines), lines[-1])
    if sc == "fifo_stops":
        t = when(serial, "FIFO viel uit")
        check(f"{sc}: a FIFO that stops is noticed, the Teensy reads itself", fifo_on and len(t) == 1 and 50 < t[0] < 62, t)
    return rows

def flight_common(sc, st, files, packets, serial, buzzer, t_launch=90.0):
    rows = files["cansat27_000.csv"]
    t_ap, t_land = float(st["t_apogee"]), float(st["t_land"])
    det = when(serial, "LANCERING GEDETECTEERD")
    check(f"{sc}: launch detected once, within 6 s", len(det) == 1 and 0 < det[0] - t_launch < 6, det)
    return rows, t_ap, t_land, det

def true_h(tau, H=955.0, vd=8.5):
    if tau <= 0: return 0.0
    a, tb = 150.0, 1.5
    h1, v1 = 0.5 * a * tb * tb, a * tb
    d = v1 * v1 / (2 * (H - h1)); ta = tb + v1 / d
    if tau < tb: return 0.5 * a * tau * tau
    if tau < ta: u = tau - tb; return h1 + v1 * u - 0.5 * d * u * u
    return max(0.0, H - vd * (tau - ta))


def read_fast(path):
    """The header and the rows as numbers. A broken last line (a write error) is left out."""
    rows = list(csv.reader(open(path, newline="")))
    out = []
    for r in rows[1:]:
        try:
            if len(r) == len(rows[0]):
                out.append([float(v) for v in r])
        except ValueError:
            pass
    return rows[0], out

def amp_at(rows, col, fhz):
    """Amplitude of a sine of fhz in one column, with the times of the file (s in col 0)."""
    m = sum(r[col] for r in rows) / len(rows)
    re = sum((r[col] - m) * math.cos(2 * math.pi * fhz * r[0]) for r in rows)
    im = sum((r[col] - m) * math.sin(2 * math.pi * fhz * r[0]) for r in rows)
    return 2 * math.hypot(re, im) / len(rows)

def fast_checks(sc, st, serial, det, num="000", t_launch=90.0, fifo=True):
    """The fast files of one flight, against the truth of the simulated world."""
    fastp = st["fast"]
    acc_n, alt_n = f"versnelling_{num}.csv", f"hoogte_{num}.csv"
    check(f"{sc}: fast files {acc_n} and {alt_n} written and closed", acc_n in fastp and alt_n in fastp
          and f"{acc_n}(closed@" in st["files"] and f"{alt_n}(closed@" in st["files"], st["files"])
    if acc_n not in fastp or alt_n not in fastp:
        return
    t_ap, t_land = float(st["t_apogee"]), float(st["t_land"])
    shift = t_launch - float(st["t_launch_world"])    # stats give the times of the first world launch
    t_ap += shift; t_land += shift
    head, A = read_fast(fastp[acc_n])
    check(f"{sc}: {acc_n} has the header t_ms,ax_g,ay_g,az_g,filled", head == ["t_ms", "ax_g", "ay_g", "az_g", "filled"], head)
    for r in A:
        r[0] = r[0] / 1000.0 - OFF_S
    check(f"{sc}: the acceleration file starts 25 s before the detected launch, so before the liftoff",
          abs(A[0][0] - (det - 25)) < 0.2 and A[0][0] < t_launch - 15, (round(A[0][0], 2), det))
    dt = [b[0] - a[0] for a, b in zip(A, A[1:])]
    span = (A[-1][0] - A[0][0]) / (len(A) - 1)
    if fifo:
        check(f"{sc}: every sample is there: steps 2.2..2.6 ms, mean 1/422.1 s (the sensor's own clock)",
              min(dt) > 0.0022 and max(dt) < 0.0026 and abs(span * 422.1 - 1) < 0.001, (min(dt), max(dt), span))
        check(f"{sc}: no filled samples with the FIFO", all(r[4] == 0 for r in A))
    else:
        check(f"{sc}: without the FIFO: the 416 Hz grid, times always go forward", min(dt) > 0 and abs(span * 415.97 - 1) < 0.002, (min(dt), max(dt), span))
    boost = [r for r in A if t_launch + 0.1 < r[0] < t_launch + 1.4]
    check(f"{sc}: during the boost Z is clipped at 16 g (truth 16.3 g), and the file shows it", len(boost) > 500
          and sum(r[3] >= 15.9 for r in boost) / len(boost) > 0.95 and max(r[3] for r in boost) < 16.0, max((r[3] for r in boost), default=0))
    sp = [r for r in A if t_ap - 0.5 < r[0] < t_ap + 0.5 and r[3] > 8]
    check(f"{sc}: the parachute shock: 9 g for 30 ms (12-13 samples), at the apogee +-5 ms",
          sp and 11 <= len(sp) <= 14 and abs(sp[0][0] - t_ap) < 0.005, (len(sp), round((sp[0][0] - t_ap) * 1000, 1) if sp else None))
    td = [r for r in A if t_land - 1 < r[0] < t_land + 1 and r[3] > 15]
    check(f"{sc}: the touchdown (22 g for 20 ms) at the right moment +-5 ms", td and 6 <= len(td) <= 10 and abs(td[0][0] - t_land) < 0.005,
          (len(td), round((td[0][0] - t_land) * 1000, 1) if td else None))
    a85 = amp_at(boost, 1, 85)
    pk = max(range(60, 111), key=lambda fz: amp_at(boost, 1, fz))
    check(f"{sc}: the 85 Hz vibration of X during the boost: 0.20 g", abs(a85 - 0.20) < 0.02 and pk == 85, (round(a85, 3), pk))
    coast = [r for r in A if t_launch + 2 < r[0] < t_ap - 0.5]
    a140 = amp_at(coast, 3, 140)
    pk = max(range(120, 161), key=lambda fz: amp_at(coast, 3, fz))
    if fifo:
        check(f"{sc}: the 140 Hz vibration of Z during the coast: 0.10 g", abs(a140 - 0.10) < 0.01 and pk == 140, (round(a140, 3), pk))
    else:
        # without the FIFO the time of a sample is known to +-1.2 ms only: at
        # 140 Hz that is a phase jitter that makes the sine look ~17 % weaker
        check(f"{sc}: the 140 Hz vibration of Z during the coast: found, 0.08 g (0.10 g, weaker by the time jitter)",
              0.075 < a140 < 0.095 and pk == 140, (round(a140, 3), pk))
    head, H = read_fast(fastp[alt_n])
    check(f"{sc}: {alt_n} has the header with 10 columns", head[:4] == ["t_ms", "press_hPa", "temp_C", "alt_m"] and len(head) == 10 and all(len(r) == 10 for r in H), head)
    for r in H:
        r[0] = r[0] / 1000.0 - OFF_S
    hd = sorted(b[0] - a[0] for a, b in zip(H, H[1:]))
    lim = 0.40 if sc == "fast_sdslow" else 0.12
    check(f"{sc}: altitude 20 times per second (step 50 ms, never more than {int(lim * 1000)} ms)", abs(hd[len(hd) // 2] - 0.05) < 0.002 and hd[-1] < lim and hd[0] > 0.03,
          (hd[0], hd[len(hd) // 2], hd[-1]))
    pre = sorted(r[3] for r in H if r[0] < t_launch - 1)
    ground = pre[len(pre) // 2]
    top = max(H, key=lambda r: r[3])
    check(f"{sc}: apogee in the altitude file 955 m (+-10 m), at the right moment (+-0.3 s)", abs(top[3] - ground - 955) < 10 and abs(top[0] - t_ap) < 0.3,
          (round(top[3] - ground, 1), round(top[0] - t_ap, 2)))
    err = [(abs(r[3] - ground - true_h(r[0] - t_launch)), r[0]) for r in H if t_launch <= r[0] <= t_land]
    desc = max(e for e, t in err if t > t_ap + 3)
    # the BMP390 filter (IIR) works per measurement: after a gap of 250 ms
    # (a slow SD card) it lags more, so then the limit is 40 m
    lim = 40 if sc == "fast_sdslow" else 20
    check(f"{sc}: altitude at its own time: never more than {lim} m off (225 m/s), under the parachute 2 m",
          max(err)[0] < lim and desc < 2, (round(max(err)[0], 1), round(desc, 2)))

def no_fast(sc, st):
    check(f"{sc}: no launch, so no fast files", not st["fast"], list(st["fast"]))


for sc in (only or list(DUR)):
    print(f"--- {sc}")
    if sc in ("tone", "sdstall", "fifo_empty", "fifo_tag", "fifo_stops", "slowbus", "slowbus_nofifo"):
        tone_checks(sc)
        continue
    st, files, packets, serial, buzzer = run(sc)
    if sc == "rest":
        rows = files["cansat27_000.csv"]
        tail = rows[20:]
        check("rest: no launch", not when(serial, "LANCERING"))
        check("rest: quiet bands (< 0.002 g), peak g about 1", max(med(tail, c) for c in tail[0] if c.startswith("vib_")) < 0.002 and abs(med(tail, "acc_peak_g") - 1) < 0.02,
              [med(tail, c) for c in tail[0] if c.startswith("vib_")])
        check("rest: altitude steady within 0.5 m", max(f(r, "alt_m") for r in tail) - min(f(r, "alt_m") for r in tail) < 0.5)
        check("rest: before the first fix time 00:00:00 and the no-fix position", rows[5]["time_utc"] == "00:00:00" and rows[5]["lat"].startswith("50.4573") and rows[5]["lon"].startswith("6.2213") and packets[5][1][3] == "50.45730")
        check("rest: with a fix the real position and time", tail[-1]["time_utc"] != "00:00:00" and tail[-1]["lat"].startswith("50.4583") and packets[-1][1][3] == "50.45831", (tail[-1]["time_utc"], tail[-1]["lat"]))
        dts = [int(b["millis"]) - int(a["millis"]) for a, b in zip(rows, rows[1:])]
        check("rest: one row per second", min(dts) >= 999 and max(dts) <= 1003, (min(dts), max(dts)))
        no_fast(sc, st)
    elif sc in ("flight", "nofilter"):
        rows, t_ap, t_land, det = flight_common(sc, st, files, packets, serial, buzzer)
        top = max(rows, key=lambda r: f(r, "alt_m"))
        ground = med(rows[30:80], "alt_m")
        check(f"{sc}: apogee 955 m above the pad (+-10 m)", abs(f(top, "alt_m") - ground - 955) < 10, round(f(top, "alt_m") - ground, 1))
        check(f"{sc}: apogee at the right moment (+-1.2 s)", abs(t_of(top) - t_ap) < 1.2, (t_of(top), t_ap))
        # the altitude of every row against the truth at that moment
        err = []
        for r in rows:
            t = t_of(r)
            if 90 <= t <= t_land:
                tau = t - 90
                err.append(abs(f(r, "alt_m") - ground - true_h(tau)))
        check(f"{sc}: altitude never more than 0.15 s behind (34 m at 225 m/s)", max(err) < 34, round(max(err), 1))
        desc = [e for r, e in zip([r for r in rows if 90 <= t_of(r) <= t_land], err) if t_of(r) > t_ap + 3]
        check(f"{sc}: under the parachute within 4 m", max(desc) < 4, round(max(desc), 1))
        land = when(serial, "LANDING GEDETECTEERD")
        check(f"{sc}: flight ends 6 min after the detected launch", len(land) == 1 and abs(land[0] - det[0] - 360) < 2, land)
        check(f"{sc}: the SD file is closed then", "closed@" in st["files"], st["files"])
        check(f"{sc}: no packets after the end", packets[-1][0] <= land[0] + 0.5 and len(packets) > 400, packets[-1][0])
        on = [t for t, v in buzzer if v == 1 and t > land[0] - 1]
        off = [t for t, v in buzzer if v == 0 and t > land[0] - 1]
        check(f"{sc}: buzzer 3 s on, 7 s off", len(on) >= 5 and all(abs((b - a) - 10) < 0.05 for a, b in zip(on, on[1:])) and all(abs((o - a) - 3) < 0.05 for a, o in zip(on, off)), on[:3])
        check(f"{sc}: no buzzer during the flight", not [t for t, v in buzzer if v == 1 and 10 < t < land[0] - 1])
        boost = [r for r in rows if 90 <= t_of(r) <= 92.5]
        check(f"{sc}: the launch shock is in acc_peak_g (>= 15.9 g)", max(f(r, "acc_peak_g") for r in boost) >= 15.9, max(f(r, "acc_peak_g") for r in boost))
        landrow = [r for r in rows if t_land - 0.2 <= t_of(r) <= t_land + 1.5]
        check(f"{sc}: the landing shock is in acc_peak_g", max(f(r, "acc_peak_g") for r in landrow) >= 15.9, max(f(r, "acc_peak_g") for r in landrow))
        motor = [r for r in rows if 91.6 <= t_of(r) <= 93.2]
        check(f"{sc}: motor vibration found near 140 Hz", any(abs(f(r, "fft_peak_hz") - 140) < 3 or f(r, "vib_120_208_g") > 0.1 for r in motor), [(r["fft_peak_hz"], r["vib_120_208_g"]) for r in motor])
        chute = [r for r in rows if t_ap + 8 <= t_of(r) <= t_land - 5]
        check(f"{sc}: under the parachute the 0-10 Hz band dominates (swinging 0.05 g -> 0.038 g RMS)", abs(med(chute, "vib_0_10_g") - 0.0381) < 0.004 and med(chute, "vib_30_60_g") < 0.005, med(chute, "vib_0_10_g"))
        check(f"{sc}: GPS position moves and has a time", chute[-1]["time_utc"] != "00:00:00" and f(chute[-1], "lon") > 6.2225)
        if sc == "flight":
            fast_checks(sc, st, serial, det[0])
            lines = [l for t, l in serial if "Controle" in l and t > det[0] + 2]
            check(f"{sc}: the control line counts the fast lines (4221 and 200 per 10 s), no warning",
                  all("4221 versnellingen" in l or "4220 versnellingen" in l or "4222 versnellingen" in l for l in lines[:30])
                  and all("LET OP" not in l for l in lines), lines[1] if len(lines) > 1 else lines)
        else:
            check(f"{sc}: the fast files are there", "versnelling_000.csv" in st["fast"] and "hoogte_000.csv" in st["fast"], list(st["fast"]))
    elif sc in ("spike", "spike1s"):
        det = when(serial, "LANCERING GEDETECTEERD")
        check(f"{sc}: a pressure glitch does not start the flight", not det, det[:2])
        check(f"{sc}: still logging at the end", len(files["cansat27_000.csv"]) > DUR[sc] - 15 and "open" in st["files"], st["files"])
        no_fast(sc, st)
    elif sc == "false_then_real":
        det = when(serial, "LANCERING GEDETECTEERD")
        land = when(serial, "LANDING GEDETECTEERD")
        check("false start: detected at the lift (64..70 s)", len(det) >= 1 and 62 < det[0] < 70, det)
        check("false start: ends after 6 minutes, buzzer on", len(land) >= 1 and abs(land[0] - det[0] - 360) < 2 and any(v == 1 for t, v in buzzer if land[0] <= t < 900), land)
        check("real launch after it: detected", len(det) == 2 and 900 < det[1] < 906, det)
        check("real launch: a new file", "cansat27_001.csv" in files and len(files.get("cansat27_001.csv", [])) > 300, st["files"])
        if "cansat27_001.csv" in files:
            rows = files["cansat27_001.csv"]
            top = max(rows, key=lambda r: f(r, "alt_m"))
            check("real launch: the flight is in the new file (apogee, landing)", f(top, "alt_m") > 1200 and t_of(rows[-1]) > 900 + 300, (top["alt_m"], t_of(rows[-1])))
            check("real launch: buzzer silent, packets again", not [t for t, v in buzzer if v == 1 and det[1] + 1 < t < det[1] + 300] and len([1 for t, p in packets if t > 905]) > 300)
            late = [r for r in rows if t_of(r) > 920]
            check("real launch: FFT works again after the restart", med([r for r in rows if 925 < t_of(r) < 1000], "vib_0_10_g") > 0.03)
        fp = st["fast"]
        check("false start: also fast files 000 (the lift), then 001 for the real flight", sorted(fp) == ["hoogte_000.csv", "hoogte_001.csv", "versnelling_000.csv", "versnelling_001.csv"], sorted(fp))
        if len(det) == 2:
            fast_checks("real launch", st, serial, det[1], num="001", t_launch=900.0)
    elif sc == "slow":
        rows, t_ap, t_land, det = flight_common(sc, st, files, packets, serial, buzzer)
        land = when(serial, "LANDING GEDETECTEERD")
        check("slow descent (2.2 m/s): the measurement goes on until the CanSat lies still", len(land) == 1 and land[0] > t_land + 5, (land, t_land))
        check("slow descent: the touchdown is logged", t_of(rows[-1]) > t_land and max(f(r, "acc_peak_g") for r in rows if t_of(r) > t_land - 1) > 15)
        check("slow descent: the fast files are there", "versnelling_000.csv" in st["fast"] and "hoogte_000.csv" in st["fast"], list(st["fast"]))
    elif sc in ("gpsloss", "gpsback", "gpssilent"):
        rows, t_ap, t_land, det = flight_common(sc, st, files, packets, serial, buzzer)
        before = [r for r in rows if 60 < t_of(r) < 89]
        after = [r for r in rows if 97 < t_of(r) < 125]
        check(f"{sc}: before the loss a fix with a time", all(r["time_utc"] != "00:00:00" for r in before))
        check(f"{sc}: after the loss time_utc = 00:00:00", all(r["time_utc"] == "00:00:00" for r in after), after[0]["time_utc"])
        check(f"{sc}: the SD file keeps the last known position", all(r["lat"] == before[-1]["lat"] and r["lon"] == before[-1]["lon"] for r in after), (after[0]["lat"], before[-1]["lat"]))
        pk = [p for t, p in packets if 97 < t < 125]
        check(f"{sc}: the radio sends the no-fix position", all(p[3] == "50.45730" and p[4] == "6.22138" for p in pk), pk[0][3:5])
        late = [r for r in rows if 135 < t_of(r) < 200]
        if sc == "gpsback":
            check("gpsback: the fix comes back with new positions", all(r["time_utc"] != "00:00:00" for r in late) and f(late[-1], "lon") > f(before[-1], "lon") + 0.001)
        else:
            check(f"{sc}: stays without a fix", all(r["time_utc"] == "00:00:00" for r in late))
    elif sc == "nobmp":
        rows = files["cansat27_000.csv"]
        check("no BMP390: keeps logging, no launch, no buzzer after start", len(rows) > 480 and not when(serial, "LANCERING") and not [t for t, v in buzzer if t > 15])
        check("no BMP390: vibrations still measured", max(f(r, "acc_peak_g") for r in rows) > 15)
        no_fast(sc, st)
    elif sc == "nolsm":
        rows = files["cansat27_000.csv"]
        det = when(serial, "LANCERING GEDETECTEERD")
        top = max(rows, key=lambda r: f(r, "alt_m"))
        check("no LSM6DSO: altitude and launch still work", len(det) == 1 and f(top, "alt_m") > 1200, det)
        check("no LSM6DSO: vibration columns are 0", all(f(r, "acc_peak_g") == 0 and f(r, "vib_0_10_g") == 0 for r in rows))
        check("no LSM6DSO: only the altitude file, no acceleration file", sorted(st["fast"]) == ["hoogte_000.csv"], sorted(st["fast"]))
    elif sc == "nosd":
        det = when(serial, "LANCERING GEDETECTEERD")
        check("no SD card: packets and launch still work", not files and not st["fast"] and len(packets) > 400 and len(det) == 1, len(packets))
    elif sc in ("fast_sdslow", "fast_wrap", "fast_nofifo"):
        OFF_S = int(st["clock_offset_us"]) / 1e6
        rows, t_ap, t_land, det = flight_common(sc, st, files, packets, serial, buzzer)
        top = max(rows, key=lambda r: f(r, "alt_m"))
        check(f"{sc}: the main file still has the flight (apogee 955 m)", abs(f(top, "alt_m") - med(rows[30:80], "alt_m") - 955) < 10 and all(len(r) == 34 for r in rows))
        fast_checks(sc, st, serial, det[0], fifo=(sc != "fast_nofifo"))
        lines = [l for t, l in serial if "Controle" in l and t > det[0] + 2]
        check(f"{sc}: nothing lost (no warning about the fast files)", all("niet bewaard" not in l and "schrijffout" not in l for l in lines), [l for l in lines if "LET OP" in l][:1])
        if sc == "fast_nofifo":
            _, A = read_fast(st["fast"]["versnelling_000.csv"])
            n_f = sum(r[4] for r in A)
            check(f"{sc}: filled samples are marked (filled = 1) and few", 0 < n_f < 0.05 * len(A), (int(n_f), len(A)))
        if sc == "fast_wrap":
            check(f"{sc}: micros() started again at 0 during the flight (world 120 s)", OFF_S > 4000)
        OFF_S = 0.0
    elif sc == "fast_sdfail":
        rows, t_ap, t_land, det = flight_common(sc, st, files, packets, serial, buzzer)
        bad = when(serial, "schrijffout op de SD-kaart")
        check(f"{sc}: a write error stops the fast files once, and says so", len(bad) == 1 and 150 <= bad[0] < 153, bad)
        _, A = read_fast(st["fast"]["versnelling_000.csv"])
        check(f"{sc}: the acceleration file stops there", 145 < A[-1][0] / 1000 < 153, A[-1][0])
        land = when(serial, "LANDING GEDETECTEERD")
        check(f"{sc}: the main file goes on to the end and is closed", t_of(rows[-1]) > land[0] - 2 and "cansat27_000.csv(closed@" in st["files"], st["files"])
        lines = [l for t, l in serial if "Controle" in l and 150 < t < 165]
        check(f"{sc}: the control line warns once", sum("schrijffout" in l for l in lines) == 1, lines[:2])

print(f"\n{sum(results)} of {len(results)} checks passed")
sys.exit(0 if all(results) else 1)
