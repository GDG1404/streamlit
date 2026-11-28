"""Maakt presentatie/redwire_pitch.html: de pitch bij Redwire (Engels), met
reservedia's voor de gesprekken met de ingenieurs. Eén bestand, zonder
internet: de figuren zitten erin.

  python maak_redwire.py <pad naar de repository>

De figuren komen uit het vluchtrapport van de oefenvlucht (tools/gen_test_csv.py
--vlucht en tools/flight_report.py, in een tijdelijke map) en uit
wedstrijd/beelden (schermafbeeldingen van de dashboards).
"""
import base64
import os
import subprocess
import sys
import tempfile

REPO = os.path.abspath(sys.argv[1])
OUT = os.path.join(REPO, "presentatie", "redwire_pitch.html")
TOOLS = os.path.join(REPO, "cansat", "tools")


def figures():
    tmp = tempfile.mkdtemp(prefix="redwire_")
    src = os.path.join(tmp, "practice_flight.csv")
    subprocess.check_call([sys.executable, os.path.join(TOOLS, "gen_test_csv.py"), src, "--vlucht"],
                          stdout=subprocess.DEVNULL)
    subprocess.check_call([sys.executable, os.path.join(TOOLS, "flight_report.py"), src, "--no-open"],
                          stdout=subprocess.DEVNULL)
    return os.path.join(tmp, "practice_flight_report", "figures")


def b64(path):
    with open(path, "rb") as fh:
        return "data:image/png;base64," + base64.b64encode(fh.read()).decode()


def main():
    fig = figures()
    img = {k: b64(os.path.join(fig, f)) for k, f in {
        "loads": "04_loads.png", "zones": "11_zones.png", "cd": "12_parachute_cd.png",
        "phases": "09_phase_recognition.png", "fast": "17_fast_acceleration.png",
        "spectro": "18_spectrogram.png"}.items()}
    for k, f in {"dash1": "dashboard1_replay.png", "dash2": "dashboard2_geland.png"}.items():
        img[k] = b64(os.path.join(REPO, "wedstrijd", "beelden", f))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "redwire_template.html"),
              encoding="utf-8") as fh:
        html = fh.read()
    for k, v in img.items():
        html = html.replace("{{" + k + "}}", v)
    assert "{{" not in html, html[html.index("{{"):html.index("{{") + 40]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(html)
    print(f"{OUT}: {os.path.getsize(OUT) // 1024} kB")


if __name__ == "__main__":
    main()
