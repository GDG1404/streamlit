#!/usr/bin/env python3
"""Bouwt 'Python op papier' tot één HTML-bestand.

Wat dit script doet:
1. Laadt de inhoud uit content/ (niveaus in de volgorde van het cursusboek,
   spiekbrief, instaptest).
2. Voert ALLE code uit met echte Python en noteert de uitvoer en elke stap
   (welke regel, welke variabelen). Zo klopt elk antwoord in de app gegarandeerd.
3. Controleert dat elke modeloplossing slaagt voor zijn tests, dat 'vul aan'
   met het eerste antwoord werkt, en dat meerkeuze-antwoorden over uitvoer kloppen.
4. Zet alles samen met template/ tot dist/python-op-papier.html (voor de
   Artifact-pagina) en dist/index.html (een volledig HTML-bestand).

Gebruik:  python3 build.py
"""

from __future__ import annotations

import contextlib
import hashlib
import importlib
import io
import json
import re
import sys
import traceback
import types
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER / "content"))

# Volgorde van de niveaus = volgorde van het cursusboek. (sleutel, module)
VOLGORDE = [
    ("start", "start"),
    ("rekenen", "rekenen"),
    ("functies-basis", "functies_basis"),
    ("condities", "condities"),
    ("labo1", "labo1"),
    ("while", "lus_while"),
    ("for", "lus_for"),
    ("labo2", "labo2"),
    ("functies", "functies"),
    ("recursie", "recursie"),
    ("strings", "strings"),
    ("tuples", "tuples"),
    ("lists", "lists"),
    ("labo3", "labo3"),
    ("dictionaries", "dictionaries"),
    ("labo4", "labo4"),
    ("numpy", "numpy_matrices"),
    ("beeld", "beeld"),
    ("sets", "sets"),
    ("bestanden", "bestanden"),
    ("exceptions", "exceptions"),
    ("theorie-data", "theorie_data"),
    ("theorie-systeem", "theorie_systeem"),
    ("theorie-rest", "theorie_rest"),
    ("examen-a", "examen_theorie"),
    ("examen", "examen_training"),
]

MAX_STAPPEN = 600
FOUTEN: list[str] = []

# De nepbestanden (open() in het geheugen) delen we met de browser-runner.
NEP_SRC = (HIER / "template" / "nepbestanden.py").read_text(encoding="utf-8")
NEP: dict = {}
exec(compile(NEP_SRC, "nepbestanden.py", "exec"), NEP)

# NumPy en PIL: de echte versies voor de build, en onze eigen versie
# (template/nepnumpy.py) die in de browser draait. Voor elke code met numpy of
# PIL controleren we dat beide exact hetzelfde resultaat geven.
import numpy as ECHT_NP  # noqa: E402
import PIL  # noqa: E402
import PIL.Image as ECHT_PIL_IMAGE  # noqa: E402

NEPNP_SRC = (HIER / "template" / "nepnumpy.py").read_text(encoding="utf-8")
NEPNP = types.ModuleType("numpy")
exec(compile(NEPNP_SRC, "nepnumpy.py", "exec"), NEPNP.__dict__)
NEPPIL = types.ModuleType("PIL")
NEPPIL.Image = NEPNP.Image
ECHT_GETOOND: list = []


def _echt_toon(self, *args, **kwargs):
    ECHT_GETOOND.append(self.copy())


ECHT_PIL_IMAGE.Image.show = _echt_toon
LAATSTE = {"beeld": None}


def rle(pixels) -> list:
    """Run-length: [aantal, r, g, b, aantal, r, g, b, ...] (zoals runner.py)."""
    uit, vorige, n = [], None, 0
    for p in pixels:
        p = (int(p[0]), int(p[1]), int(p[2]))
        if p == vorige:
            n += 1
        else:
            if vorige is not None:
                uit.extend([n, *vorige])
            vorige, n = p, 1
    if vorige is not None:
        uit.extend([n, *vorige])
    return uit


def beeld_echt(g):
    if ECHT_GETOOND:
        b = ECHT_GETOOND[-1].convert("RGB")
        pix = b.get_flattened_data() if hasattr(b, "get_flattened_data") else b.getdata()
        return {"w": b.width, "h": b.height, "rle": rle(pix)}
    kan = [g.get(k) for k in ("r_out", "g_out", "b_out")]
    if all(isinstance(k, ECHT_NP.ndarray) and k.ndim == 2 for k in kan):
        h, w = kan[0].shape
        d = [k.astype(ECHT_NP.uint8).ravel().tolist() for k in kan]
        return {"w": w, "h": h, "rle": rle(zip(*d))}
    return None


def beeld_nep(g):
    if NEPNP.GETOOND:
        b = NEPNP.GETOOND[-1]
        return {"w": b.width, "h": b.height, "rle": rle(b.pixels())}
    kan = [g.get(k) for k in ("r_out", "g_out", "b_out")]
    if all(isinstance(k, NEPNP.ndarray) and k.ndim == 2 for k in kan):
        h, w = kan[0].shape
        d = [[int(v) % 256 for v in k._lijst_plat()] for k in kan]
        return {"w": w, "h": h, "rle": rle(zip(*d))}
    return None


def gebruikt_np(code: str) -> bool:
    return "numpy" in code or "PIL" in code


# --------------------------------------------------------------------------- #
# Code uitvoeren met tracer
# --------------------------------------------------------------------------- #
class TeVeelStappen(Exception):
    pass


def fmt(v) -> str:
    r = repr(v)
    return r if len(r) <= 80 else r[:77] + "..."


def is_zichtbaar(v) -> bool:
    return not isinstance(
        v,
        (types.FunctionType, types.ModuleType, type, types.BuiltinFunctionType,
         types.MethodType, NEP["NepBestand"]),
    )


def run(code: str, inputs=(), trace=True, bestanden=None, nep=False):
    """Voer code uit. Geeft (uitvoer, fout, stappen, globals) terug.

    stappen: lijst van {"l": regel die nu aan de beurt is, "fr": frames,
    "o": aantal tekens uitvoer tot nu}. Elk frame is {"f": functienaam
    ("" = hoofdprogramma), "l": huidige regel van dat frame, "v": variabelen}.
    Een stap met "ret" is een return uit een functie. De laatste stap heeft
    "end": True.
    """
    out = io.StringIO()
    voeding = list(inputs)

    def nep_input(prompt=""):
        if not voeding:
            raise EOFError("geen invoer meer")
        return voeding.pop(0)

    fs = dict(bestanden or {})
    g = {"__name__": "__main__", "input": nep_input, "open": NEP["maak_open"](fs),
         "geeft_fout": NEP["geeft_fout"]}
    basis = set(g) | {"__builtins__"}
    stappen: list[dict] = []

    def globale_vars(gl):
        return [
            [k, fmt(v)]
            for k, v in gl.items()
            if k not in basis and not k.startswith("__") and is_zichtbaar(v)
        ]

    def momentopname(frame, soort, extra=None):
        stapel = []
        f = frame
        while f is not None:
            naam = f.f_code.co_name
            if f.f_code.co_filename == "<zeb>" and (naam == "<module>" or not naam.startswith("<")):
                stapel.append(f)
            f = f.f_back
        stapel.reverse()
        frames = []
        for fr in stapel:
            if fr.f_code.co_name == "<module>":
                frames.append({"f": "", "l": fr.f_lineno, "v": globale_vars(fr.f_globals)})
            else:
                frames.append({
                    "f": fr.f_code.co_name,
                    "l": fr.f_lineno,
                    "v": [[k, fmt(v)] for k, v in fr.f_locals.items() if is_zichtbaar(v)],
                })
        st = {"l": frame.f_lineno, "fr": frames, "o": len(out.getvalue())}
        if soort == "return":
            st["ret"] = [frame.f_code.co_name, fmt(extra)]
        stappen.append(st)
        if len(stappen) > MAX_STAPPEN:
            raise TeVeelStappen()

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<zeb>":
            return None
        naam = frame.f_code.co_name
        if naam != "<module>" and naam.startswith("<"):
            return None
        if event == "line":
            momentopname(frame, "line")
        elif event == "return" and naam != "<module>":
            momentopname(frame, "return", arg)
        return tracer

    if "PIL" in code:
        trace = False  # beeldcode heeft te veel stappen om te volgen
    LAATSTE["beeld"] = None
    try:
        co = compile(code, "<zeb>", "exec")
    except SyntaxError as e:
        return "", [type(e).__name__, e.msg, e.lineno], [], g

    bewaard = {k: sys.modules.get(k) for k in ("numpy", "PIL", "PIL.Image")}
    if nep:
        sys.modules["numpy"], sys.modules["PIL"], sys.modules["PIL.Image"] = NEPNP, NEPPIL, NEPNP.Image
    ECHT_GETOOND.clear()
    del NEPNP.GETOOND[:]
    fout = None
    oud = sys.gettrace()
    with contextlib.redirect_stdout(out):
        if trace:
            sys.settrace(tracer)
        try:
            exec(co, g)
        except TeVeelStappen:
            fout = ["TeVeelStappen", "te veel stappen", None]
        except Exception as e:  # noqa: BLE001 - we willen elke fout tonen
            ln = None
            for fr in traceback.extract_tb(e.__traceback__):
                if fr.filename == "<zeb>":
                    ln = fr.lineno
            fout = [type(e).__name__, str(e), ln]
        finally:
            sys.settrace(oud)
            for k, v in bewaard.items():
                if v is None:
                    sys.modules.pop(k, None)
                else:
                    sys.modules[k] = v
    try:
        LAATSTE["beeld"] = beeld_nep(g) if nep else beeld_echt(g)
    except Exception as e:  # noqa: BLE001
        LAATSTE["beeld"] = None
        if fout is None:
            fout = [type(e).__name__, str(e), None]
    if trace:
        stappen.append({"l": None, "fr": [{"f": "", "l": None, "v": globale_vars(g)}],
                        "o": len(out.getvalue()), "end": True})
    return out.getvalue(), fout, (stappen if trace else []), g


def norm(s: str) -> str:
    """Zelfde normalisatie als in de app: spaties op het einde van elke regel
    en lege regels op het einde tellen niet mee."""
    lijnen = [ln.rstrip() for ln in s.replace("\r", "").split("\n")]
    while lijnen and lijnen[-1] == "":
        lijnen.pop()
    return "\n".join(lijnen)


def fout_melding(waar: str, wat: str):
    FOUTEN.append(f"{waar}: {wat}")


def gebruikt(src: str, woord: str) -> bool:
    """Komt `woord` voor in de code, als los woord? ("max(" telt niet in "min_max(")."""
    if woord[:1].isalnum() or woord[:1] == "_":
        return re.search(r"(?<!\w)" + re.escape(woord), src) is not None
    return woord in src


def vingerafdruk(o: dict) -> str:
    """Herkent een oefening los van haar plaats (voor het overzetten van voortgang)."""
    delen = [o["t"], o.get("code", ""), o.get("oplossing", ""), "||".join(o.get("opties", [])),
             o.get("vraag", "") if o["t"] in ("keuze", "lees") and not o.get("code") else ""]
    return hashlib.sha1("|".join(delen).encode()).hexdigest()[:12]


# --------------------------------------------------------------------------- #
# Inhoud verwerken
# --------------------------------------------------------------------------- #
def gewoon(x):
    """NumPy-arrays (echt of nep) als gewone lists vergelijken."""
    return x.tolist() if hasattr(x, "tolist") else x


def run_gecontroleerd(waar: str, code: str, inputs=(), trace=True, bestanden=None):
    """Voer code uit met de echte NumPy/PIL. Gebruikt ze numpy of PIL, dan ook
    met onze eigen versie, en dan moeten uitvoer en afbeelding exact gelijk zijn.
    Geeft (uitvoer, fout, stappen, globals, beeld) terug."""
    uit, fout, stappen, g = run(code, inputs, trace=trace, bestanden=bestanden)
    beeld = LAATSTE["beeld"]
    if gebruikt_np(code):
        uit2, fout2, _, _ = run(code, inputs, trace=False, bestanden=bestanden, nep=True)
        beeld2 = LAATSTE["beeld"]
        if norm(uit2) != norm(uit):
            fout_melding(waar, f"eigen NumPy geeft andere uitvoer:\n  echt: {uit!r}\n  nep:  {uit2!r}")
        if (fout is None) != (fout2 is None) or (fout and fout2 and fout[0] != fout2[0]):
            fout_melding(waar, f"eigen NumPy geeft andere fout: echt {fout}, nep {fout2}")
        if beeld != beeld2:
            fout_melding(waar, "eigen NumPy/PIL geeft een andere afbeelding")
    return uit, fout, stappen, g, beeld


def verwerk_les(les: dict, waar: str):
    if "code" in les:
        bst = les.get("bestanden")
        uit, fout, stappen, _, beeld = run_gecontroleerd(waar, les["code"], les.get("inputs", []), True, bst)
        if fout:
            fout_melding(waar, f"uitlegcode geeft fout {fout}")
        les["uitvoer"] = uit
        les["stappen"] = stappen
        if beeld:
            les["beeld"] = beeld


def verwerk_oefening(oef: dict, waar: str):
    t = oef["t"]
    bst = oef.get("bestanden")
    inputs = oef.get("inputs", [])
    if t == "voorspel":
        uit, fout, stappen, _, _ = run_gecontroleerd(waar, oef["code"], inputs, True, bst)
        if fout:
            fout_melding(waar, f"voorspel-code geeft fout {fout}")
        if not uit.strip():
            fout_melding(waar, "voorspel-code toont niets")
        oef["uitvoer"] = uit
        oef["stappen"] = stappen

    elif t in ("keuze", "lees"):
        if not (0 <= oef["juist"] < len(oef["opties"])):
            fout_melding(waar, "juist-index buiten bereik")
        if "code" in oef and oef.get("draai", True):
            uit, fout, stappen, _, beeld = run_gecontroleerd(waar, oef["code"], inputs, True, bst)
            oef["uitvoer"] = uit
            oef["stappen"] = stappen
            if beeld:
                oef["beeld"] = beeld
            if fout:
                oef["fout"] = fout
            if oef.get("controleer_uitvoer"):
                if norm(uit) != norm(oef["opties"][oef["juist"]]):
                    fout_melding(waar, f"juiste optie {oef['opties'][oef['juist']]!r} != uitvoer {uit!r}")
        if "optie_codes" in oef:
            # Meerkeuze met afbeeldingen: elke optie is een stukje code dat een beeld maakt.
            beelden = []
            for k, optie in enumerate(oef["optie_codes"]):
                _, fout, _, _, beeld = run_gecontroleerd(f"{waar} optie {k + 1}", optie, [], False, None)
                if fout or not beeld:
                    fout_melding(waar, f"optie {k + 1} geeft geen afbeelding ({fout})")
                beelden.append(beeld)
            if len({json.dumps(b) for b in beelden}) != len(beelden):
                fout_melding(waar, "twee opties geven dezelfde afbeelding")
            oef["optie_beelden"] = beelden
            del oef["optie_codes"]

    elif t == "fout":
        uit, fout, stappen, _, _ = run_gecontroleerd(waar, oef["code"], inputs, True, bst)
        oef["uitvoer"] = uit
        oef["stappen"] = stappen
        if fout:
            oef["fout"] = fout
        uit2, fout2, _, _, _ = run_gecontroleerd(waar, oef["verbeterd"], inputs, False, bst)
        if fout2:
            fout_melding(waar, f"verbeterde code geeft fout {fout2}")
        if norm(uit2) == norm(uit) and not fout:
            fout_melding(waar, "verbeterde code geeft dezelfde uitvoer als de foute code")
        oef["uitvoer_verbeterd"] = uit2
        if not (1 <= oef["regel"] <= len(oef["code"].split("\n"))):
            fout_melding(waar, "foutregel buiten bereik")

    elif t == "aanvullen":
        n_vakjes = oef["code"].count("___")
        if n_vakjes != len(oef["antwoorden"]):
            fout_melding(waar, f"{n_vakjes} vakjes maar {len(oef['antwoorden'])} antwoordlijsten")
        code = oef["code"]
        for opties in oef["antwoorden"]:
            code = code.replace("___", opties[0], 1)
        uit, fout, stappen, _, beeld = run_gecontroleerd(waar, code, inputs, True, bst)
        if fout:
            fout_melding(waar, f"ingevulde code geeft fout {fout}")
        oef["ingevuld"] = code
        oef["uitvoer"] = uit
        oef["stappen"] = stappen
        if beeld:
            oef["beeld"] = beeld

    elif t == "kort":
        if not oef["antwoorden"] or not all(str(a).strip() for a in oef["antwoorden"]):
            fout_melding(waar, "kort antwoord zonder aanvaarde antwoorden")
        if "code" in oef and oef.get("draai", True):
            uit, fout, stappen, _, _ = run_gecontroleerd(waar, oef["code"], inputs, True, bst)
            if fout:
                fout_melding(waar, f"code geeft fout {fout}")
            oef["uitvoer"] = uit
            oef["stappen"] = stappen

    elif t == "schrijf":
        sol = oef["oplossing"]
        if "tests" in oef:
            for nep in (False, True) if gebruikt_np(sol) else (False,):
                _, fout, _, g = run(sol, [], trace=False, bestanden=bst, nep=nep)
                if fout:
                    fout_melding(waar, f"oplossing geeft fout {fout} (nep={nep})")
                    continue
                for expr, verwacht in oef["tests"]:
                    try:
                        waarde = gewoon(eval(expr, g))  # noqa: S307 - eigen inhoud
                    except Exception as e:  # noqa: BLE001
                        fout_melding(waar, f"test {expr} geeft fout {e!r} (nep={nep})")
                        continue
                    if waarde != eval(verwacht):  # noqa: S307
                        fout_melding(waar, f"test {expr}: {waarde!r} != {verwacht} (nep={nep})")
        if "ptests" in oef:
            for invoer, verwacht in oef["ptests"]:
                uit, fout, _, _, _ = run_gecontroleerd(waar, sol, invoer, False, bst)
                if fout:
                    fout_melding(waar, f"oplossing met invoer {invoer} geeft fout {fout}")
                if norm(uit) != norm(verwacht):
                    fout_melding(waar, f"invoer {invoer}: uitvoer {uit!r} != {verwacht!r}")
        if "beeldtests" in oef:
            # Elke beeldtest is een lijst invoer; de verwachte afbeelding komt uit de modeloplossing.
            verwacht = []
            for invoer in oef["beeldtests"]:
                _, fout, _, _, beeld = run_gecontroleerd(waar, sol, invoer, False, bst)
                if fout or not beeld:
                    fout_melding(waar, f"oplossing met invoer {invoer} geeft geen afbeelding ({fout})")
                verwacht.append({"invoer": invoer, "beeld": beeld})
            oef["beeldtests"] = verwacht
        if "tests" not in oef and "ptests" not in oef and "beeldtests" not in oef:
            fout_melding(waar, "schrijfopdracht zonder tests")
        for v in oef.get("verboden", []):
            if gebruikt(sol, v):
                fout_melding(waar, f"oplossing gebruikt verboden {v!r}")
    else:
        fout_melding(waar, f"onbekend type {t}")


def laad():
    niveaus = []
    sleutels = set()
    for nr, (key, modnaam) in enumerate(VOLGORDE):
        niv = importlib.import_module(modnaam).NIVEAU
        if niv["key"] != key:
            fout_melding(modnaam, f"sleutel {niv['key']!r} verwacht {key!r}")
        sleutels.add(key)
        niv["nr"] = nr
        for j, les in enumerate(niv["uitleg"]):
            verwerk_les(les, f"{key} uitleg {j + 1}")
        for j, oef in enumerate(niv["oefeningen"]):
            oef["id"] = f"{key}-{j + 1}"
            verwerk_oefening(oef, f"{key} oefening {j + 1}")
        niveaus.append(niv)

    examen = importlib.import_module("examen")
    for niv in niveaus:
        is_stof, noot = examen.NIVEAUS.get(niv["key"], (True, ""))
        niv["examen"] = is_stof
        if noot:
            niv["examen_noot"] = noot
    for k in examen.NIVEAUS:
        if k not in sleutels:
            fout_melding("examen.py", f"onbekend niveau {k!r}")

    later = importlib.import_module("later").LATER
    for j, niv in enumerate(later):
        niv["nr"] = len(niveaus) + j

    vakken = importlib.import_module("spiekbrief").VAKKEN
    ids = {v["id"] for v in vakken}
    for v in vakken:
        if v["niveau"] not in sleutels:
            fout_melding(f"spiekbrief {v['id']}", f"onbekend niveau {v['niveau']!r}")
        if "code" in v:
            uit, fout, _, _ = run(v["code"], [], trace=False)
            if fout and v["id"] != "exceptions":
                fout_melding(f"spiekbrief {v['id']}", f"code geeft fout {fout}")
            v["uitvoer"] = uit
    for niv in niveaus + later:
        for s in niv["spiek"]:
            if s not in ids:
                fout_melding(f"niveau {niv['key']}", f"onbekend spiekbrief-vak {s}")

    vragen = importlib.import_module("instaptest").VRAGEN
    for j, v in enumerate(vragen):
        v["id"] = f"test-{j + 1}"
        if v["n"] not in sleutels:
            fout_melding(f"instaptest vraag {j + 1}", f"onbekend niveau {v['n']!r}")
        verwerk_oefening(v, f"instaptest vraag {j + 1}")

    # Voortgang van de eerste versie (ids "0-1" ... "7-15") overzetten.
    migratie = {}
    oud_pad = HIER / "content" / "oude_ids.json"
    if oud_pad.exists():
        nieuw_per_fp = {vingerafdruk(o): o["id"] for n in niveaus for o in n["oefeningen"]}
        for oud_id, fp in json.loads(oud_pad.read_text(encoding="utf-8")).items():
            if fp in nieuw_per_fp:
                migratie[oud_id] = nieuw_per_fp[fp]

    return {"niveaus": niveaus, "later": later, "spiekbrief": vakken, "instaptest": vragen,
            "migratie": migratie, "examen": {"delen": examen.DELEN, "aantekening": examen.AANTEKENING},
            "overzicht": laad_overzicht(sleutels)}


def laad_overzicht(sleutels: set) -> dict:
    """Het studieoverzicht: voorbeelden uitvoeren, antwoorden van codevragen berekenen."""
    ov = importlib.import_module("overzicht")
    from helpers import t as tekst
    nr = 0
    ids = set()
    for deel in ov.DELEN:
        for h in deel["hoofdstukken"]:
            nr += 1
            h["nr"] = nr
            waar = f"overzicht {h['id']}"
            if h["id"] in ids:
                fout_melding(waar, "dubbele id")
            ids.add(h["id"])
            for n in h["niveaus"]:
                if n not in sleutels:
                    fout_melding(waar, f"onbekend niveau {n!r}")
            for k, v in enumerate(h["voorbeelden"]):
                uit, fout, _, _, beeld = run_gecontroleerd(f"{waar} voorbeeld {k + 1}", v["code"], v.get("inputs", []),
                                                           False, v.get("bestanden"))
                if fout:
                    fout_melding(f"{waar} voorbeeld {k + 1}", f"code geeft fout {fout}")
                if not uit and not beeld:
                    fout_melding(f"{waar} voorbeeld {k + 1}", "code toont niets")
                v["uitvoer"] = uit
                if beeld:
                    v["beeld"] = beeld
            for k, q in enumerate(h["test"]):
                q["nr"] = f"{nr}.{k + 1}"
                if "antwoord" not in q:
                    if "code" not in q:
                        fout_melding(f"{waar} test {k + 1}", "geen antwoord en geen code")
                        continue
                    uit, fout, _, _, _ = run_gecontroleerd(f"{waar} test {k + 1}", q["code"], [], False, None)
                    if fout:
                        fout_melding(f"{waar} test {k + 1}", f"code geeft fout {fout}")
                    q["uitvoer"] = uit
    return {"inleiding": tekst(ov.INLEIDING), "examen": ov.EXAMEN, "delen": ov.DELEN,
            "checklist": [tekst(x) for x in ov.CHECKLIST]}


# --------------------------------------------------------------------------- #
# HTML samenstellen
# --------------------------------------------------------------------------- #
def pixels_uit_rle(b: dict) -> list:
    uit = []
    r = b["rle"]
    for i in range(0, len(r), 4):
        uit.extend([(r[i + 1], r[i + 2], r[i + 3])] * r[i])
    return uit


def compacteer(x):
    """Afbeeldingen in de data zo klein mogelijk: rij per rij, of kolom per kolom
    ("kol": 1) als dat korter is (zoals bij een kleurverloop van links naar rechts)."""
    if isinstance(x, dict):
        if set(x) == {"w", "h", "rle"}:
            pix = pixels_uit_rle(x)
            w, h = x["w"], x["h"]
            kol = rle(pix[y * w + k] for k in range(w) for y in range(h))
            if len(kol) < len(x["rle"]):
                return {"w": w, "h": h, "rle": kol, "kol": 1}
            return x
        return {k: compacteer(v) for k, v in x.items()}
    if isinstance(x, list):
        return [compacteer(v) for v in x]
    return x


def bouw_html(data: dict) -> str:
    tpl = (HIER / "template" / "app.html").read_text(encoding="utf-8")
    css = (HIER / "template" / "app.css").read_text(encoding="utf-8")
    js = (HIER / "template" / "app.js").read_text(encoding="utf-8")
    runner = (NEP_SRC + "\n\nNEP_NP_SRC = " + repr(NEPNP_SRC) + "\n\n"
              + (HIER / "template" / "runner.py").read_text(encoding="utf-8"))
    data_json = json.dumps(compacteer(data), ensure_ascii=False, separators=(",", ":"))
    data_json = data_json.replace("</", "<\\/")
    runner_json = json.dumps(runner, ensure_ascii=False).replace("</", "<\\/")
    html = tpl.replace("/*__CSS__*/", css)
    html = html.replace("/*__DATA__*/", f"const DATA = {data_json};\nconst RUNNER_PY = {runner_json};")
    html = html.replace("/*__JS__*/", js)
    return html


def main():
    data = laad()
    if FOUTEN:
        print("FOUTEN in de inhoud:")
        for f in FOUTEN:
            print("  -", f)
        sys.exit(1)

    n_oef = sum(len(n["oefeningen"]) for n in data["niveaus"])
    n_les = sum(len(n["uitleg"]) for n in data["niveaus"])
    print(f"OK: {len(data['niveaus'])} niveaus, {n_les} uitlegkaarten, {n_oef} oefeningen, "
          f"{len(data['spiekbrief'])} spiekbrief-vakken, {len(data['instaptest'])} testvragen, "
          f"{len(data['migratie'])} oude oefeningen herkend")

    html = bouw_html(data)
    dist = HIER / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "python-op-papier.html").write_text(html, encoding="utf-8")
    volledig = (
        "<!doctype html><html lang=\"nl\"><head><meta charset=\"utf-8\">"
        "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1,viewport-fit=cover\">"
        "<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}"
        "body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>"
        "</head><body>" + html + "</body></html>"
    )
    (dist / "index.html").write_text(volledig, encoding="utf-8")
    kb = len(html.encode("utf-8")) / 1024
    print(f"Geschreven: dist/python-op-papier.html ({kb:.0f} kB) en dist/index.html")


if __name__ == "__main__":
    main()
