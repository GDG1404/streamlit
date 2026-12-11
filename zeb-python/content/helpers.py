"""Kleine hulpfuncties om de inhoud leesbaar te kunnen schrijven.

Elke functie aanvaardt ook:
- boek="Opgave 7.10": de oefening komt (aangepast) uit het cursusboek
  "De Programmeursleerling" van Pieter Spronck (CC BY-NC 3.0);
- bestanden={"pc_rose.txt": "..."}: tekstbestanden die de code kan openen
  (ze bestaan alleen in het geheugen, in de build en in de browser).
"""

import textwrap


def c(code: str) -> str:
    """Code-blok: haal gemeenschappelijke inspringing en lege randregels weg."""
    return textwrap.dedent(code).strip("\n").rstrip()


def t(tekst: str) -> str:
    """Tekstblok (mini-markup): `code`, **vet**, '- ' voor opsommingen."""
    return textwrap.dedent(tekst).strip()


def _extra(d, boek=None, bestanden=None):
    if boek:
        d["boek"] = boek
    if bestanden:
        d["bestanden"] = {naam: textwrap.dedent(inhoud).lstrip("\n") for naam, inhoud in bestanden.items()}
    return d


def les(titel, tekst, code=None, inputs=None, papier=None, **extra):
    """Een uitlegkaart. Als er code is, berekent de build de uitvoer."""
    d = {"titel": titel, "tekst": t(tekst)}
    if code:
        d["code"] = c(code)
    if inputs:
        d["inputs"] = inputs
    if papier:
        d["papier"] = t(papier)
    return _extra(d, **extra)


def voorspel(code, uitleg, tip=None, inputs=None, vraag=None, **extra):
    """'Wat print dit?' - de build berekent de juiste uitvoer en de stappen."""
    d = {"t": "voorspel", "code": c(code), "uitleg": t(uitleg)}
    if tip:
        d["tip"] = t(tip)
    if inputs:
        d["inputs"] = inputs
    if vraag:
        d["vraag"] = t(vraag)
    return _extra(d, **extra)


def keuze(vraag, opties, juist, uitleg, code=None, inputs=None, lees=False,
          controleer_uitvoer=False, draai=True, **extra):
    """Meerkeuze. Met controleer_uitvoer=True moet de juiste optie gelijk zijn
    aan de echte uitvoer van de code (de build controleert dat)."""
    d = {"t": "lees" if lees else "keuze", "vraag": t(vraag), "opties": opties,
         "juist": juist, "uitleg": t(uitleg)}
    if code:
        d["code"] = c(code)
    if inputs:
        d["inputs"] = inputs
    if controleer_uitvoer:
        d["controleer_uitvoer"] = True
    if not draai:
        d["draai"] = False
    return _extra(d, **extra)


def fout(vraag, code, regel, verbeterd, uitleg, inputs=None, **extra):
    """'Zoek de fout' - klik op de regel met de fout."""
    d = {"t": "fout", "vraag": t(vraag), "code": c(code), "regel": regel,
         "verbeterd": c(verbeterd), "uitleg": t(uitleg)}
    if inputs:
        d["inputs"] = inputs
    return _extra(d, **extra)


def aanvullen(vraag, code, antwoorden, uitleg, inputs=None, tip=None, **extra):
    """'Vul aan' - elke ___ in de code is een vakje. antwoorden: per vakje een
    list aanvaarde antwoorden (het eerste wordt gebruikt om te testen)."""
    d = {"t": "aanvullen", "vraag": t(vraag), "code": c(code),
         "antwoorden": antwoorden, "uitleg": t(uitleg)}
    if inputs:
        d["inputs"] = inputs
    if tip:
        d["tip"] = t(tip)
    return _extra(d, **extra)


def schrijf(vraag, oplossing, uitleg, tests=None, ptests=None, start=None,
            tip=None, verboden=None, uitdaging=False, beeldtests=None, **extra):
    """'Schrijf op papier'.
    tests:  list van (python-expressie, verwachte waarde) voor functies.
    ptests: list van (invoer, verwachte uitvoer) voor programma's."""
    d = {"t": "schrijf", "vraag": t(vraag), "oplossing": c(oplossing),
         "uitleg": t(uitleg)}
    if tests:
        d["tests"] = [[e, repr(v)] for e, v in tests]
    if ptests:
        d["ptests"] = [[i, o] for i, o in ptests]
    if beeldtests:
        d["beeldtests"] = [list(i) for i in beeldtests]
    if start:
        d["start"] = c(start)
    if tip:
        d["tip"] = t(tip)
    if verboden:
        d["verboden"] = verboden
    if uitdaging:
        d["uitdaging"] = True
    return _extra(d, **extra)


def kort(vraag, antwoorden, uitleg, code=None, tip=None, draai=True, **extra):
    """'Kort antwoord' - een rekenvraag of begrip; Zeb typt het antwoord in.
    antwoorden: alle aanvaarde antwoorden (hoofdletters, spaties en 0x tellen niet mee)."""
    d = {"t": "kort", "vraag": t(vraag), "antwoorden": [str(a) for a in antwoorden], "uitleg": t(uitleg)}
    if code:
        d["code"] = c(code)
    if tip:
        d["tip"] = t(tip)
    if not draai:
        d["draai"] = False
    return _extra(d, **extra)


# ---------------------------------------------------------------------------
# Beeldverwerking: het skelet dat je op het examen krijgt (labo 6).
# In de app is de afbeelding 180 x 120 (1/5 van 900 x 600), zodat de computer
# snel kan controleren. Je code werkt voor elke grootte als je breedte en
# hoogte gebruikt in plaats van vaste getallen.
BREEDTE = 180
HOOGTE = 120

SKELET_BEGIN = """from PIL import Image
import numpy as np

breedte = {breedte}
hoogte = {hoogte}

r_out = np.zeros((hoogte, breedte))
g_out = np.zeros((hoogte, breedte))
b_out = np.zeros((hoogte, breedte))
"""

SKELET_EINDE = """r_image_out = Image.fromarray(np.uint8(r_out))
g_image_out = Image.fromarray(np.uint8(g_out))
b_image_out = Image.fromarray(np.uint8(b_out))
output_im = Image.merge("RGB", (r_image_out, g_image_out, b_image_out))
output_im.show()"""


def skelet(code="# jouw code", breedte=BREEDTE, hoogte=HOOGTE):
    """Het volledige examenskelet met `code` in het midden."""
    return (SKELET_BEGIN.format(breedte=breedte, hoogte=hoogte) + "\n"
            + c(code) + "\n\n" + SKELET_EINDE)


def keuze_beeld(vraag, code, opties_code, juist, uitleg, **extra):
    """Meerkeuze waarbij de opties afbeeldingen zijn. `opties_code` is per optie
    de code (zonder skelet) die de afbeelding maakt; `code` is wat de leerling leest."""
    d = keuze(vraag, [chr(65 + i) for i in range(len(opties_code))], juist, uitleg, code=code, draai=False, **extra)
    d["optie_codes"] = [skelet(o) for o in opties_code]
    return d
