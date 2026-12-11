# Draait in de browser (Brython, in een Web Worker).
# Voert code van de leerling uit en test ze. Geeft altijd JSON-tekst terug.
# build.py zet vóór deze code: nepbestanden.py (maak_open, geeft_fout) en
# NEP_NP_SRC, de broncode van nepnumpy.py (NumPy en PIL.Image in gewoon Python).
import sys
import json
import types
import traceback
from browser import self as W

# NumPy en PIL registreren, zodat `import numpy as np` en `from PIL import Image` werken.
_np = types.ModuleType("numpy")
exec(NEP_NP_SRC, _np.__dict__)
sys.modules["numpy"] = _np
_pil = types.ModuleType("PIL")
_pil.Image = _np.Image
sys.modules["PIL"] = _pil
sys.modules["PIL.Image"] = _np.Image


class Uit:
    def __init__(self):
        self.buf = []

    def write(self, s):
        self.buf.append(str(s))

    def flush(self):
        pass


def _foutinfo(e):
    ln = getattr(e, "lineno", None)
    try:
        for fr in traceback.extract_tb(e.__traceback__):
            if fr.filename == "<zeb>":
                ln = fr.lineno
    except Exception:
        pass
    msg = str(e)
    if isinstance(e, SyntaxError):
        msg = getattr(e, "msg", None) or msg
    return [type(e).__name__, msg, ln]


def _rle(pixels):
    """Run-length: [aantal, r, g, b, aantal, r, g, b, ...]."""
    uit = []
    vorige = None
    n = 0
    for p in pixels:
        p = (int(p[0]), int(p[1]), int(p[2]))
        if p == vorige:
            n += 1
        else:
            if vorige is not None:
                uit.extend([n, vorige[0], vorige[1], vorige[2]])
            vorige = p
            n = 1
    if vorige is not None:
        uit.extend([n, vorige[0], vorige[1], vorige[2]])
    return uit


def _beeld_van(g):
    """De afbeelding die de code toonde, of anders r_out/g_out/b_out."""
    if _np.GETOOND:
        b = _np.GETOOND[-1]
        return {"w": b.width, "h": b.height, "rle": _rle(b.pixels())}
    kanalen = [g.get(k) for k in ("r_out", "g_out", "b_out")]
    if all(isinstance(k, _np.ndarray) and k.ndim == 2 for k in kanalen):
        if kanalen[0].shape == kanalen[1].shape == kanalen[2].shape:
            h, w = kanalen[0].shape
            data = [[int(v) % 256 for v in k._lijst_plat()] for k in kanalen]
            return {"w": w, "h": h, "rle": _rle(zip(data[0], data[1], data[2]))}
    return None


def _voer_uit(src, inputs, echo, bestanden):
    uit = Uit()
    voeding = list(inputs)

    def nep_input(prompt=""):
        if echo:
            uit.write(str(prompt))
        if not voeding:
            raise EOFError("Er is geen invoer meer om te lezen.")
        v = voeding.pop(0)
        if echo:
            uit.write(v + "\n")
        return v

    g = {"__name__": "__main__", "input": nep_input, "open": maak_open(dict(bestanden)),
         "geeft_fout": geeft_fout}
    del _np.GETOOND[:]
    oud = sys.stdout
    sys.stdout = uit
    fout = None
    try:
        exec(compile(src, "<zeb>", "exec"), g)
    except BaseException as e:
        fout = _foutinfo(e)
    finally:
        sys.stdout = oud
    return g, "".join(uit.buf), fout


def _norm(s):
    lijnen = [ln.rstrip() for ln in s.replace("\r", "").split("\n")]
    while lijnen and lijnen[-1] == "":
        lijnen.pop()
    return "\n".join(lijnen)


def _gewoon(x):
    """NumPy-arrays als gewone lists vergelijken."""
    if hasattr(x, "tolist"):
        return x.tolist()
    return x


def zeb_run(src, inputs_json, bestanden_json):
    g, uit, fout = _voer_uit(src, json.loads(inputs_json), True, json.loads(bestanden_json))
    beeld = None
    try:
        beeld = _beeld_van(g)
    except Exception:
        beeld = None
    return json.dumps({"uit": uit, "fout": fout, "beeld": beeld})


def zeb_test(src, tests_json, ptests_json, bestanden_json, beeldtests_json="[]"):
    tests = json.loads(tests_json)
    ptests = json.loads(ptests_json)
    bestanden = json.loads(bestanden_json)
    beeldtests = json.loads(beeldtests_json)
    resultaten = []
    algemene_fout = None
    if tests:
        g, uit, fout = _voer_uit(src, [], False, bestanden)
        if fout:
            algemene_fout = fout
        else:
            for expr, verwacht in tests:
                r = {"vraag": expr, "verwacht": verwacht}
                try:
                    waarde = _gewoon(eval(expr, g))
                    r["kreeg"] = repr(waarde)
                    r["ok"] = waarde == eval(verwacht)
                except BaseException as e:
                    r["fout"] = _foutinfo(e)
                    r["ok"] = False
                resultaten.append(r)
    for inputs, verwacht in ptests:
        _, uit, fout = _voer_uit(src, inputs, False, bestanden)
        r = {"invoer": inputs, "verwacht": verwacht, "kreeg": uit}
        if fout:
            r["fout"] = fout
        r["ok"] = (fout is None) and _norm(uit) == _norm(verwacht)
        resultaten.append(r)
    for inputs in beeldtests:
        g, uit, fout = _voer_uit(src, inputs, False, bestanden)
        r = {"invoer": inputs, "beeldtest": True}
        if fout:
            r["fout"] = fout
        else:
            try:
                r["beeld"] = _beeld_van(g)
            except BaseException as e:
                r["fout"] = _foutinfo(e)
        resultaten.append(r)
    return json.dumps({"resultaten": resultaten, "fout": algemene_fout})


W.zebRun = zeb_run
W.zebTest = zeb_test
