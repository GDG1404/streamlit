"""Studieoverzicht: alle begrippen op een rij, om af te drukken en op papier te studeren.

Per hoofdstuk: begrippen (met uitleg), eventueel een tabel, voorbeelden (de build
voert ze uit en zet de uitvoer of de afbeelding erbij), "let op" en "test jezelf".
Een testvraag met code en zonder antwoord krijgt als antwoord de echte uitvoer.
"""

from helpers import c, t, skelet


def hst(id, titel, niveaus, bron, examen, begrippen, voorbeelden=(), tabel=None, let_op=(), test=(), inleiding=None):
    d = {"id": id, "titel": titel, "niveaus": list(niveaus), "bron": bron, "examen": examen,
         "begrippen": [[b, t(u)] for b, u in begrippen],
         "voorbeelden": [v if isinstance(v, dict) else {"code": c(v)} for v in voorbeelden],
         "let_op": [t(x) for x in let_op], "test": list(test)}
    if tabel:
        d["tabel"] = tabel
    if inleiding:
        d["inleiding"] = t(inleiding)
    return d


def vb(code, inputs=None, bestanden=None, uitleg=None):
    d = {"code": c(code)}
    if inputs:
        d["inputs"] = inputs
    if bestanden:
        d["bestanden"] = {k: t(v) + "\n" for k, v in bestanden.items()}
    if uitleg:
        d["uitleg"] = t(uitleg)
    return d


def tv(vraag, antwoord=None, code=None):
    """Een testvraag. Zonder antwoord maar met code: de uitvoer is het antwoord."""
    d = {"vraag": t(vraag)}
    if code:
        d["code"] = c(code)
    if antwoord is not None:
        d["antwoord"] = t(str(antwoord))
    return d


B = "deel B · algoritme 1"
A = "deel A (theorie)"

INLEIDING = """
Dit overzicht zet **alle begrippen** van computationeel denken op een rij, in de volgorde van de
app. Gebruik het zo:
1. Lees een hoofdstuk en duid aan wat je nog niet kende.
2. Dek de uitleg van de begrippen af en leg elk begrip uit **in je eigen woorden**.
3. Schrijf de voorbeelden over en **voorspel** de uitvoer voor je kijkt.
4. Maak **Test jezelf** op papier en kijk achteraan na.
5. Oefen daarna in de app het niveau dat bij het hoofdstuk staat.

De Python-hoofdstukken volgen het boek *De Programmeursleerling* (Pieter Spronck). Bij de
theorie waren de slides van de prof niet beschikbaar: die uitleg komt deels uit het boek en
deels uit algemene kennis. Leg ze naast je eigen notities.
"""

EXAMEN = {
    "kop": ["Onderdeel", "Punten", "Wat moet je kunnen?", "In dit overzicht"],
    "rijen": [
        ["Opdracht in het labo", "2", "Al gebeurd.", ""],
        ["Deel A: theorie", "4", "Korte vragen: een getal of één begrip.", "hoofdstuk 13 tot 20"],
        ["Deel B: programmeren", "4", "Code lezen en zeggen wat het resultaat is.", "hoofdstuk 1 tot 10"],
        ["Algoritme 1", "5", "Zelf een programma schrijven, zoals in de labo's.", "hoofdstuk 1 tot 10"],
        ["Algoritme 2", "5", "Een variant van het labo beeldverwerking.", "hoofdstuk 11 en 12"],
    ],
}

DELEN = [
    {
        "titel": "Deel 1: Python",
        "uitleg": "Voor deel B (code lezen) en algoritme 1 (een programma schrijven). Je krijgt de cheat sheet op het examen: daar staan de namen van de functies en methodes, maar niet wat ze doen.",
        "hoofdstukken": [
            hst(
                "waarden", "Waarden, variabelen en print", ["start", "functies-basis"], "boek H3 tot 5", B,
                [
                    ("programma", "Een lijst opdrachten (*statements*) die Python van boven naar onder uitvoert."),
                    ("data type", "Het soort waarde: `int` (geheel getal, `7`), `float` (kommagetal, `3.5`), `str` (tekst, `\"hallo\"`) en `bool` (`True` of `False`). `type(x)` geeft het type."),
                    ("variabele", "Een naam die naar een waarde verwijst. Een variabele bestaat pas als ze een waarde krijgt."),
                    ("toekenning (=)", "`x = 5`: reken eerst de rechterkant uit en steek het resultaat in de naam links. `x = x + 1` verhoogt x met 1."),
                    ("naamregels", "Letters, cijfers en `_`, niet beginnen met een cijfer, geen gereserveerd woord (`if`, `for`, ...). Hoofdletters tellen: `naam` en `Naam` zijn verschillend."),
                    ("print", "`print(a, b)` toont de waarden met een **spatie** ertussen en gaat daarna naar een nieuwe regel. `sep=\"-\"` kiest een andere scheiding, `end=\"\"` blijft op dezelfde regel."),
                    ("input", "`input(\"Vraag: \")` toont de vraag en geeft wat de gebruiker typt terug, **altijd als str**."),
                    ("type casting", "Omzetten: `int(\"12\")` geeft 12, `float(\"2.5\")` geeft 2.5, `str(7)` geeft `\"7\"`. `int(7.9)` kapt af tot 7."),
                    ("functie aanroepen", "`naam(argumenten)`, bijvoorbeeld `len(\"abc\")` (3), `abs(-4)` (4), `max(3, 7)` (7), `round(2.567, 2)` (2.57)."),
                    ("format", "`\"{} kost {}\".format(\"appel\", 2)` vult de `{}` in. `\"{:.2f}\".format(x)` toont 2 cijfers na de komma."),
                    ("random", "`from random import randint`: `randint(1, 6)` geeft 1 tot **en met** 6. `random()` geeft een float van 0 tot (niet met) 1."),
                    ("commentaar", "Alles na `#` op een regel. Python slaat het over."),
                ],
                [
                    """
                    naam = "Zeb"
                    leeftijd = 18
                    print(naam, "is", leeftijd)
                    print(naam, leeftijd, sep="-")
                    print("a", end="")
                    print("b")
                    print(int("12") + 3, str(12) + "3", int(7.9))
                    print("{:.2f}".format(2 / 3), "5" * 3)
                    """,
                    vb(
                        """
                        getal = int(input("Geef een getal: "))
                        print("Het dubbele is", getal * 2)
                        """,
                        inputs=["21"],
                        uitleg="Wat de gebruiker typt, staat in de uitvoer achter de vraag.",
                    ),
                ],
                let_op=[
                    "`input` geeft altijd tekst: schrijf `int(input(...))` om ermee te rekenen.",
                    "`\"5\" + 3` geeft een **TypeError**; `\"5\" * 3` geeft `\"555\"`.",
                    "`=` steekt iets in een variabele, `==` vergelijkt.",
                    "Twee waarden wisselen: `a, b = b, a`.",
                ],
                test=[
                    tv("Wat print dit?", code='print("3" * 2, 3 * 2)'),
                    tv("Welk type heeft `7 / 2`?", "float (de waarde is 3.5)"),
                    tv("Wat print dit?", code="""
                        x = 5
                        x = x + 1
                        print(x * 2, end="!")
                        print(x)
                        """),
                ],
            ),
            hst(
                "rekenen", "Rekenen", ["rekenen"], "boek H3 tot 5", B,
                [
                    ("+ - * /", "De gewone bewerkingen. `/` geeft **altijd** een float: `6 / 2` is `3.0`."),
                    ("// (gehele deling)", "Delen en naar beneden afronden: `7 // 2` is 3, `-7 // 2` is -4."),
                    ("% (rest, modulo)", "De rest na deling: `7 % 2` is 1. `x % 2 == 0` betekent: x is even. `n % 10` is het laatste cijfer, `n // 10` haalt het laatste cijfer weg."),
                    ("** (macht)", "`2 ** 3` is 8."),
                    ("volgorde", "Eerst haakjes, dan `**`, dan `* / // %`, dan `+ -`. `2 + 3 * 4` is 14."),
                    ("+=, -=, *=, ...", "`x += 1` is hetzelfde als `x = x + 1`."),
                    ("int en float samen", "Een bewerking met een int en een float geeft een float: `2 + 1.0` is `3.0`."),
                    ("math", "`import math`: `math.sqrt(16)` (4.0), `math.pi`, `math.floor(2.7)` (2), `math.ceil(2.1)` (3)."),
                    ("afronden", "`round(3.14159, 2)` is 3.14. Precies op de helft rondt Python af naar het **even** getal: `round(2.5)` is 2, `round(3.5)` is 4."),
                    ("kommagetallen", "Floats zijn niet altijd exact: `0.1 + 0.2` is `0.30000000000000004`. Rond af bij het tonen."),
                ],
                [
                    """
                    print(7 / 2, 7 // 2, 7 % 2)
                    print(2 ** 10, 17 % 5, -7 // 2)
                    print(2 + 3 * 4, (2 + 3) * 4)
                    getal = 472
                    print(getal % 10, getal // 10)
                    import math
                    print(math.sqrt(16), round(2.5), round(3.5))
                    """,
                ],
                let_op=[
                    "`/` geeft een float, ook als de deling opgaat: `print(6 / 2)` toont `3.0`.",
                    "`//` rondt naar **beneden** af, ook bij negatieve getallen.",
                ],
                test=[
                    tv("Wat print dit?", code="print(17 // 5, 17 % 5, 17 / 5)"),
                    tv("Wat print dit?", code="""
                        x = 7
                        x //= 2
                        x **= 2
                        print(x)
                        """),
                    tv("Hoe vind je met `//` en `%` het cijfer van de **tientallen** van een getal n?", "`(n // 10) % 10`; voor 472 is dat 7"),
                ],
            ),
            hst(
                "condities", "Condities", ["condities"], "boek H6", B,
                [
                    ("vergelijking", "`==`, `!=`, `<`, `>`, `<=`, `>=` geven `True` of `False` (een **bool**)."),
                    ("if", "Voert het **blok** eronder alleen uit als de conditie waar is."),
                    ("elif / else", "`elif`: nog een conditie als de vorige niet waar was. `else`: als geen enkele waar was. Alleen de **eerste** ware tak wordt uitgevoerd."),
                    ("blok", "De regels na een `:` die **even ver** ingesprongen zijn (4 spaties)."),
                    ("and, or, not", "`and`: allebei waar. `or`: minstens één waar. `not`: het omgekeerde."),
                    ("in", "`\"a\" in \"kat\"` is `True`; werkt ook bij lists, tuples en dictionaries (keys)."),
                    ("strings vergelijken", "Letter per letter, volgens de tekencode: cijfers < hoofdletters < kleine letters. `\"Zeb\" < \"anna\"` is `True`."),
                    ("geneste conditie", "Een `if` binnen een `if`: het binnenste blok wordt alleen bekeken als de buitenste conditie waar is."),
                ],
                [
                    """
                    punt = 14
                    if punt >= 16:
                        print("onderscheiding")
                    elif punt >= 10:
                        print("geslaagd")
                    else:
                        print("niet geslaagd")
                    print(punt > 10 and punt < 12, not punt == 14)
                    print("a" in "kat", "Zeb" < "anna")
                    """,
                ],
                let_op=[
                    "`if x == 1 or 2:` is **altijd** waar. Schrijf `if x == 1 or x == 2:`.",
                    "Vergeet de `:` niet na `if`, `elif` en `else`.",
                    "Na een ware `if` worden de `elif`'s niet meer bekeken, ook als ze ook waar zijn.",
                ],
                test=[
                    tv("Wat print dit?", code="""
                        x = 7
                        if x > 5:
                            print("A")
                        if x > 6:
                            print("B")
                        elif x > 3:
                            print("C")
                        else:
                            print("D")
                        """),
                    tv("Wat print dit?", code='print(3 < 5 < 4, "B" < "a", not (2 == 2 or 1 == 0))'),
                ],
            ),
            hst(
                "loops", "Loops: while en for", ["while", "for", "labo1", "labo2"], "boek H7", B,
                [
                    ("while", "Herhaal het blok **zolang** de conditie waar is."),
                    ("drie onderdelen", "Een beginwaarde, een conditie en een aanpassing in de loop. Verandert er niets, dan krijg je een **eindeloze loop**."),
                    ("for", "`for x in reeks:` voert het blok één keer uit voor elk element van een string, list, tuple, range, ..."),
                    ("range", "`range(5)`: 0 tot 4. `range(2, 5)`: 2, 3, 4. `range(10, 0, -3)`: 10, 7, 4, 1. Het **einde zit er niet in**."),
                    ("break", "Verlaat meteen de loop (alleen de binnenste)."),
                    ("continue", "Slaat de rest van het blok over en gaat naar de volgende ronde."),
                    ("else na een loop", "Wordt uitgevoerd als de loop **zonder break** eindigt."),
                    ("geneste loop", "Een loop in een loop: de binnenste loop loopt helemaal door voor **elke** ronde van de buitenste."),
                    ("patronen", "**Teller** (`aantal += 1`), **som** (`som += x`), **maximum** (onthoud het grootste tot nu), **vlag** (`gevonden = False`, en `True` als je het vindt). Beginwaarde altijd **vóór** de loop."),
                    ("loop-en-een-half", "`while True:` met `input`, en `break` als de gebruiker stopt (een lege invoer of een **sentinel** zoals 0)."),
                ],
                [
                    """
                    som = 0
                    for i in range(1, 6):
                        som += i
                    print(som)
                    print(list(range(10, 0, -3)))
                    n = 0
                    while n * n < 30:
                        n += 1
                    print(n)
                    """,
                    vb(
                        """
                        totaal = 0
                        while True:
                            tekst = input("Getal: ")
                            if tekst == "":
                                break
                            totaal += int(tekst)
                        print("Totaal:", totaal)
                        """,
                        inputs=["4", "6", ""],
                        uitleg="De loop-en-een-half: lezen tot de gebruiker enkel Enter geeft.",
                    ),
                ],
                let_op=[
                    "`range(1, 5)` is 1, 2, 3 en 4: de 5 zit er **niet** in.",
                    "Een `while` zonder aanpassing van de variabele stopt nooit.",
                    "`break` in een geneste loop verlaat alleen de **binnenste** loop.",
                ],
                test=[
                    tv("Wat print dit?", code="""
                        for i in range(2, 11, 3):
                            print(i, end=" ")
                        """),
                    tv("Hoeveel keer wordt `*` geprint?", code="""
                        for i in range(4):
                            for j in range(i):
                                print("*")
                        """, antwoord="6 keer (0 + 1 + 2 + 3)"),
                    tv("Wat print dit?", code="""
                        for n in [3, 8, 5]:
                            if n % 2 == 0:
                                print("even:", n)
                                break
                        else:
                            print("geen even getal")
                        """),
                ],
            ),
            hst(
                "functies", "Functies, scope en levensduur", ["functies"], "boek H8", B,
                [
                    ("functie", "Een stukje code met een naam: `def naam(parameters):` en een ingesprongen blok. Het blok loopt pas bij een **aanroep**."),
                    ("parameter / argument", "Parameter: de naam in de `def`. Argument: de waarde die je meegeeft bij de aanroep."),
                    ("return", "Geeft een waarde **terug** aan wie de functie aanriep, en **stopt** de functie meteen."),
                    ("None", "Een functie zonder `return` geeft `None` terug."),
                    ("return of print", "`print` toont iets op het scherm; `return` geeft een waarde terug waarmee je verder kan rekenen. Staat er \"geef terug\", dan is het `return`."),
                    ("lokale variabele", "Een variabele die **in** een functie een waarde krijgt (ook een parameter). Ze bestaat alleen tijdens die aanroep: dat is haar **levensduur**. Bij de volgende aanroep begint ze opnieuw."),
                    ("globale variabele", "Een variabele van het hoofdprogramma. Een functie kan ze lezen; om ze te **veranderen** heb je `global naam` nodig."),
                    ("scope", "Het deel van het programma waar een naam bekend is: lokaal (in de functie) of globaal."),
                    ("default waarde", "`def f(x, n=2):` geeft n de waarde 2 als je geen tweede argument meegeeft."),
                    ("meerdere retourwaarden", "`return a, b` geeft een **tuple** terug; uitpakken met `x, y = f()`."),
                    ("lambda", "Een korte functie zonder naam: `lambda x: x * 2`."),
                ],
                [
                    """
                    def oppervlakte(lengte, breedte=1):
                        return lengte * breedte

                    def min_max(a, b):
                        if a < b:
                            return a, b
                        return b, a

                    print(oppervlakte(3, 4), oppervlakte(5))
                    klein, groot = min_max(9, 2)
                    print(klein, groot)
                    """,
                    """
                    x = 1

                    def f():
                        x = 2
                        return x

                    def g():
                        global x
                        x = 3

                    print(f(), x)
                    g()
                    print(x)
                    """,
                ],
                let_op=[
                    "Een functie met `print` maar zonder `return`: `y = f()` geeft y de waarde `None`.",
                    "Een parameter een nieuwe waarde geven verandert niets buiten de functie. Een list die je meegeeft, kan de functie wel **aanpassen** met `append`, `sort`, ...",
                    "Een `return` in een loop stopt meteen de hele functie.",
                ],
                test=[
                    tv("Wat print dit?", code="""
                        def f(n):
                            if n > 3:
                                return "groot"
                            return "klein"

                        print(f(5), f(2))
                        """),
                    tv("Wat print dit?", code="""
                        def g(x):
                            print(x * 2)

                        y = g(3)
                        print(y)
                        """),
                    tv("Wat print dit?", code="""
                        teller = 10

                        def tel():
                            teller = 0
                            teller += 1
                            return teller

                        print(tel(), tel(), teller)
                        """),
                ],
            ),
            hst(
                "strings", "Strings", ["strings", "labo4"], "boek H10", B,
                [
                    ("index", "`s[0]` is het eerste teken, `s[-1]` het laatste. De laatste index is `len(s) - 1`."),
                    ("slice", "`s[a:b]`: van index a tot (niet met) b. `s[:3]` de eerste drie, `s[3:]` vanaf index 3, `s[::2]` elk tweede teken, `s[::-1]` omgekeerd."),
                    ("onveranderbaar", "Je kan een string niet aanpassen: `s[0] = \"x\"` geeft een TypeError. Maak een nieuwe string."),
                    ("+ en *", "`\"ab\" + \"cd\"` is `\"abcd\"`, `\"ab\" * 3` is `\"ababab\"`."),
                    ("methodes", "`upper()`, `lower()`, `strip()` (spaties en `\\n` aan de randen weg), `split()` (in stukken: een list), `\"-\".join(lijst)`, `replace(a, b)`, `find(x)` (index of -1), `count(x)`, `startswith(x)`, `isdigit()`."),
                    ("doorlopen", "`for teken in s:` of `for i in range(len(s)):` als je de index nodig hebt."),
                    ("ord en chr", "`ord(\"A\")` is 65, `chr(66)` is `\"B\"`."),
                    ("speciale tekens", "`\\n` nieuwe regel, `\\t` tab, `\\\"` een aanhalingsteken in een string."),
                ],
                [
                    """
                    s = "Python op papier"
                    print(s[0], s[-1], len(s))
                    print(s[2:6], s[:6], s[-6:])
                    print(s[::-1][:5])
                    print(s.upper(), s.count("p"), s.find("op"))
                    print(s.split())
                    print("-".join(["a", "b", "c"]))
                    """,
                ],
                let_op=[
                    "Een methode verandert de string niet: `s.upper()` geeft een **nieuwe** string. Schrijf `s = s.upper()`.",
                    "De index begint bij **0**.",
                ],
                test=[
                    tv("Wat print dit?", code="""
                        w = "computer"
                        print(w[1:4], w[-3:], w[::3])
                        """),
                    tv("Wat print dit?", code='print("banaan".replace("a", "o").count("o"))'),
                    tv("Wat print dit?", code='print(ord("C") - ord("A"), chr(ord("a") + 2))'),
                ],
            ),
            hst(
                "tuples", "Tuples", ["tuples"], "boek H11", B,
                [
                    ("tuple", "Een rij waarden tussen haakjes: `(3, \"zeb\", 4.5)`. **Onveranderbaar**."),
                    ("één element", "`(5,)` is een tuple; `(5)` is gewoon het getal 5."),
                    ("uitpakken", "`a, b, c = t` geeft elke variabele een element. Wisselen: `a, b = b, a`."),
                    ("gebruik", "Index, slices, `len`, `in` en `for` werken zoals bij strings en lists."),
                    ("vergelijken", "Element per element, van links naar rechts: `(1, 2) < (1, 3)` is `True`."),
                    ("retourwaarde", "`return a, b` geeft een tuple terug."),
                ],
                [
                    """
                    t = (3, "zeb", 4.5)
                    a, b, c = t
                    print(b, t[0] + t[2], len(t))
                    print((1, 2) < (1, 3), (5,) + (6, 7))
                    """,
                ],
                let_op=[
                    "`t[0] = 1` geeft een TypeError. Een **list in** een tuple kan je wel aanpassen.",
                ],
                test=[
                    tv("Wat print dit?", code="""
                        x, y = 4, 7
                        x, y = y, x + y
                        print(x, y)
                        """),
                    tv("Wat print dit?", code="""
                        t = (1, [2, 3])
                        t[1].append(4)
                        print(t, len(t))
                        """),
                ],
            ),
            hst(
                "lists", "Lists en kopieën", ["lists", "labo3"], "boek H12", B,
                [
                    ("list", "Een rij waarden tussen vierkante haken: `[5, 3, 8]`. **Veranderbaar**."),
                    ("aanpassen", "`lst[i] = x` vervangt, `append(x)` voegt achteraan toe, `insert(i, x)` op plaats i, `remove(x)` verwijdert de eerste x, `pop()` haalt het laatste weg en geeft het terug, `del lst[i]`."),
                    ("sorteren", "`lst.sort()` sorteert de list zelf en geeft `None`. `sorted(lst)` geeft een **nieuwe** gesorteerde list. `reverse=True` voor groot naar klein."),
                    ("functies", "`len`, `sum`, `max`, `min`, `in`, `lst.index(x)`, `lst.count(x)`."),
                    ("opbouwen", "Begin met een lege list `[]` en gebruik `append` in een loop."),
                    ("list comprehension", "`[x * 2 for x in lst if x > 0]`: een nieuwe list in één regel."),
                    ("geneste list (matrix)", "Een list van lists: `m[r][k]` is rij r, kolom k. Aantal rijen `len(m)`, aantal kolommen `len(m[0])`."),
                    ("alias", "`b = a`: **twee namen voor dezelfde list**. Verander je a, dan verandert b mee."),
                    ("ondiepe kopie", "`a[:]`, `list(a)`, `a.copy()` of `copy.copy(a)`: een nieuwe buitenste list, maar de lists **erin** worden gedeeld."),
                    ("diepe kopie", "`copy.deepcopy(a)` (met `import copy`): alles is nieuw, ook de lists erin."),
                ],
                [
                    """
                    a = [5, 3, 8]
                    a.append(1)
                    a.insert(0, 9)
                    print(a)
                    laatste = a.pop()
                    print(laatste, a, len(a))
                    b = sorted(a)
                    a.sort(reverse=True)
                    print(b, a)
                    print([x * x for x in b if x % 2 == 1])
                    """,
                    """
                    import copy
                    a = [[1, 2], [3]]
                    b = a
                    c = a[:]
                    d = copy.deepcopy(a)
                    a[0][0] = 99
                    a.append([4])
                    print(b)
                    print(c)
                    print(d)
                    """,
                ],
                let_op=[
                    "`a = a.sort()` maakt a gelijk aan `None`! Schrijf gewoon `a.sort()`.",
                    "`b = a` is **geen** kopie.",
                    "Een index buiten de list geeft een IndexError.",
                ],
                test=[
                    tv("Wat print dit?", code="""
                        m = [[1, 2], [3, 4], [5, 6]]
                        print(len(m), m[2][0], m[-1])
                        """),
                    tv("Wat print dit?", code="""
                        lst = [4, 1, 3]
                        x = lst
                        x.append(2)
                        print(lst)
                        """),
                    tv("Wat print dit?", code="print([i * 2 for i in range(4) if i != 2])"),
                    tv("Wat print dit?", code="""
                        import copy
                        a = [[0], [1]]
                        b = a.copy()
                        c = copy.deepcopy(a)
                        a[1].append(5)
                        print(b, c)
                        """),
                ],
            ),
            hst(
                "dictionaries", "Dictionaries", ["dictionaries", "labo4"], "boek H13", B,
                [
                    ("dictionary", "Paren **key: waarde** tussen accolades: `{\"Zeb\": 14, \"Lien\": 17}`."),
                    ("key", "Uniek en onveranderbaar (str, int, tuple). Een tweede waarde voor dezelfde key vervangt de eerste."),
                    ("opzoeken", "`d[key]`. Bestaat de key niet: **KeyError**. `d.get(key, standaard)` geeft dan de standaardwaarde."),
                    ("toevoegen en aanpassen", "`d[key] = waarde`. Verwijderen: `del d[key]`."),
                    ("in", "`key in d` kijkt of de **key** bestaat (niet de waarde)."),
                    ("doorlopen", "`for k in d:` loopt over de keys. `d.keys()`, `d.values()`, `d.items()` (paren). `for k, v in d.items():`."),
                    ("tellen", "`telling[x] = telling.get(x, 0) + 1` telt hoe vaak x voorkomt."),
                    ("kopiëren", "`d.copy()` is een ondiepe kopie, `copy.deepcopy(d)` een diepe. Zoals bij lists."),
                ],
                [
                    """
                    punten = {"Zeb": 14, "Lien": 17}
                    punten["Arne"] = 12
                    punten["Zeb"] += 2
                    print(punten["Zeb"], len(punten), "Tom" in punten)
                    print(punten.get("Tom", 0))
                    for naam, p in punten.items():
                        print(naam, p)
                    """,
                    """
                    telling = {}
                    for letter in "banaan":
                        telling[letter] = telling.get(letter, 0) + 1
                    print(telling)
                    """,
                ],
                let_op=[
                    "De volgorde van een dictionary is de volgorde waarin je de keys toevoegde.",
                    "`d[\"x\"]` geeft een KeyError als \"x\" geen key is; `d.get(\"x\")` geeft dan `None`.",
                ],
                test=[
                    tv("Wat print dit?", code="""
                        d = {"a": 1, "b": 2}
                        d["a"] = d["b"] * 3
                        d["c"] = d.get("c", 0) + 1
                        print(d)
                        """),
                    tv("Wat print dit?", code="""
                        d = {"x": 3, "y": 1, "z": 2}
                        print(sorted(d.values()), list(d.keys())[1], 3 in d)
                        """),
                ],
            ),
            hst(
                "bestanden", "Bestanden en pickle", ["bestanden", "examen-a"], "boek H15, 16 en 18 · labo 6", "deel A en B (alleen lezen)",
                [
                    ("open", "`fp = open(naam, mode)` geeft een **handle** waarmee je het bestand gebruikt."),
                    ("modes", "`\"r\"` lezen (standaard), `\"w\"` schrijven (maakt het bestand eerst **leeg**), `\"a\"` achteraan toevoegen, `\"rb\"` en `\"wb\"` binair."),
                    ("lezen", "`read()` alles, `read(n)` n tekens, `readline()` één regel (met `\\n`), `readlines()` een list van regels, of `for regel in fp:`."),
                    ("schrijven", "`fp.write(tekst)`: alleen een str, en **zonder** automatische nieuwe regel. Zet zelf `\\n`."),
                    ("sluiten", "`fp.close()`. Met `with open(...) as fp:` gebeurt dat automatisch."),
                    ("pointer", "De positie waar je leest of schrijft. Elke `read` schuift ze op."),
                    ("buffer", "Wat je schrijft, gaat eerst naar een stuk geheugen en pas later naar de schijf. Daarom moet je sluiten."),
                    ("tekst of binair", "Een tekstbestand bevat tekens (in een codering zoals UTF-8); een binair bestand bevat bytes (afbeeldingen, geluid, pickle)."),
                    ("pickle", "`pickle.dump(data, fp)` schrijft een hele datastructuur in één keer (open met `\"wb\"`), `data = pickle.load(fp)` leest ze terug (`\"rb\"`). Dat heet **pickling** of **serialiseren**. Het bestand is binair: in Kladblok onleesbaar."),
                ],
                [
                    vb(
                        """
                        with open("namen.txt") as fp:
                            for regel in fp:
                                print(regel.strip().upper())
                        """,
                        bestanden={"namen.txt": "zeb\nlien"},
                        uitleg="Het bestand namen.txt bevat twee regels: zeb en lien.",
                    ),
                    """
                    with open("uit.txt", "w") as fp:
                        fp.write("regel 1\\n")
                        fp.write(str(42))
                    with open("uit.txt") as fp:
                        print(fp.read())
                    """,
                ],
                let_op=[
                    "Op het examen alleen in theorie en gesloten vragen: je moet geen algoritme met bestanden schrijven.",
                    "Elke gelezen regel eindigt op `\\n`: gebruik `strip()`.",
                    "`fp.write(42)` geeft een TypeError: schrijf `fp.write(str(42))`.",
                ],
                test=[
                    tv("Welke mode gebruik je om iets **achteraan** een bestaand bestand toe te voegen?", "`\"a\"`"),
                    tv("Met welke mode open je een bestand voor `pickle.dump`?", "`\"wb\"` (write binary)"),
                    tv("Hoe heet het proces waarbij je met één instructie een hele datastructuur naar een bestand schrijft, zodat het niet meer leesbaar is in Kladblok?", "pickling (serialiseren)"),
                ],
            ),
        ],
    },
    {
        "titel": "Deel 2: NumPy en beeldverwerking",
        "uitleg": "Voor algoritme 2: een variant van het labo beeldverwerking. Je krijgt het skelet; jij schrijft de matrixbewerkingen.",
        "hoofdstukken": [
            hst(
                "numpy", "NumPy en matrices", ["numpy"], "hoorcollege 7 · labo 5", "algoritme 2",
                [
                    ("import", "`import numpy as np`"),
                    ("array", "Een rij of matrix met elementen van **hetzelfde type**. Rekenen gaat **element per element**: `np.array([4, 5]) * 3` is `[12 15]`, terwijl `[4, 5] * 3` de list herhaalt."),
                    ("matrix maken", "`np.array([[1, 2], [3, 4]])` uit een list van rijen. `np.zeros((rijen, kolommen))`: vol nullen, **dubbele haakjes**. Kommagetallen (`0.`), tenzij `dtype=int`."),
                    ("shape", "`a.shape` is de vorm `(rijen, kolommen)`. `rijen, kolommen = a.shape`."),
                    ("element", "`a[r, k]` (of `a[r][k]`): rij r, kolom k, tellen vanaf 0."),
                    ("rij en kolom", "`a[r]` is rij r, `a[:, k]` is kolom k (`:` betekent alles)."),
                    ("slice", "`a[r1:r2, k1:k2]`: een stuk van de matrix, het einde niet inbegrepen. `a[:, 2] = 0` maakt een hele kolom 0."),
                    ("doorlopen", "Twee geneste loops: `for r in range(rijen):` en `for k in range(kolommen):`."),
                    ("transponeren", "Rijen worden kolommen: vorm k × r, `nieuw[j, i] = m[i, j]`. Met NumPy: `m.T`."),
                    ("spiegelen", "Horizontaal (elke rij omgekeerd): `nieuw[i, j] = m[i, kolommen - 1 - j]`."),
                    ("roteren", "Een kwartdraai met de klok mee: vorm k × r, `nieuw[i, j] = m[rijen - 1 - j, i]`."),
                ],
                [
                    """
                    import numpy as np
                    a = np.array([[1, 2, 3], [4, 5, 6]])
                    print(a.shape, a[1, 2], a[0][1])
                    print(a[:, 1])
                    print(a * 2)
                    m = np.zeros((2, 3), dtype=int)
                    m[0, :] = 7
                    print(m)
                    """,
                    """
                    import numpy as np

                    def transponeer(m):
                        rijen, kolommen = m.shape
                        nieuw = np.zeros((kolommen, rijen), dtype=int)
                        for i in range(rijen):
                            for j in range(kolommen):
                                nieuw[j, i] = m[i, j]
                        return nieuw

                    print(transponeer(np.array([[1, 2, 3], [4, 5, 6]])))
                    """,
                ],
                let_op=[
                    "Eerst de **rijen**, dan de **kolommen**: `np.zeros((3, 5))` heeft 3 rijen en 5 kolommen.",
                    "Een NumPy-array print **zonder komma's**: `[1 2 3]`; een list met komma's: `[1, 2, 3]`.",
                    "Teken bij transponeren, spiegelen en roteren een kleine matrix van 2 × 3 en reken elk element na.",
                ],
                test=[
                    tv("Wat print dit?", code="""
                        import numpy as np
                        a = np.array([1, 2, 3])
                        print(a + 10, [1, 2] * 2)
                        """),
                    tv("Wat is de vorm van `m.T` als `m.shape` gelijk is aan `(3, 5)`?", "`(5, 3)`"),
                    tv("Wat print dit?", code="""
                        import numpy as np
                        m = np.zeros((3, 4), dtype=int)
                        m[1:3, 2:] = 5
                        print(m)
                        print(m.sum())
                        """),
                ],
            ),
            hst(
                "beeld", "Beeldverwerking", ["beeld"], "hoorcollege 9 · labo 6", "algoritme 2",
                [
                    ("skelet", "Op het examen krijg je het programma hieronder. Je schrijft alleen het stuk bij `# jouw code`."),
                    ("drie matrices", "`r_out`, `g_out` en `b_out`: één per kleur, met `hoogte` **rijen** en `breedte` **kolommen**, waarden van 0 tot 255. Alles 0 is zwart."),
                    ("pixel", "`r_out[y, x]`: rij y (van **boven** geteld, rij 0 is bovenaan), kolom x (van links). Eerst de rij!"),
                    ("kleur", "Een kleur = drie waarden (r, g, b). Je vult dezelfde pixels in de drie matrices in. Een kanaal dat 0 moet blijven, hoef je niet in te vullen."),
                    ("rechthoek", "`r_out[rij_van:rij_tot, kol_van:kol_tot] = 255`, het einde niet inbegrepen."),
                    ("banden", "Verticaal: `[:, a:b]` (alle rijen), horizontaal: `[a:b, :]` (alle kolommen). Een driekleur: `breedte // 3` of `hoogte // 3`."),
                    ("cirkel", "Twee geneste loops over alle pixels; de pixel ligt in de cirkel als `(x - mx) ** 2 + (y - my) ** 2 <= straal ** 2`."),
                    ("dikke lijn", "Een band van dikte 2h + 1 rond rij r: `[r - h:r + h + 1, :]`. Dikte 25: h = 12."),
                    ("schuine lijn", "`y = m * x` met `m = hoogte / breedte` (linksboven naar rechtsonder). De pixel ligt op de lijn als `abs(y - m * x) < dikte / 2`. De andere diagonaal: `y = hoogte - m * x`."),
                    ("volgorde", "Wat je **laatst** tekent, ligt bovenaan. Teken je een kleur over een andere, zet dan de kanalen die 0 moeten zijn terug op 0."),
                    ("np.uint8 en merge", "Maakt van elke matrix een beeld met gehele getallen van 0 tot 255; `Image.merge(\"RGB\", ...)` voegt de drie samen, `show()` toont het."),
                ],
                [
                    vb(skelet("""
                        derde = breedte // 3
                        # geel in het midden
                        r_out[:, derde:2 * derde] = 255
                        g_out[:, derde:2 * derde] = 255
                        # rood rechts
                        r_out[:, 2 * derde:] = 255
                        """), uitleg="De Belgische vlag. In de app is de afbeelding 180 × 120; op het examen 900 × 600."),
                    vb(skelet("""
                        mx = breedte // 2
                        my = hoogte // 2
                        straal = 40
                        for y in range(hoogte):
                            for x in range(breedte):
                                if (x - mx) ** 2 + (y - my) ** 2 <= straal ** 2:
                                    r_out[y, x] = 255
                                    g_out[y, x] = 255
                                    b_out[y, x] = 255
                        """), uitleg="Een witte cirkel in het midden."),
                ],
                tabel={
                    "kop": ["Kleur", "r", "g", "b"],
                    "rijen": [["zwart", "0", "0", "0"], ["wit", "255", "255", "255"], ["rood", "255", "0", "0"],
                              ["groen", "0", "255", "0"], ["blauw", "0", "0", "255"], ["geel (rood + groen)", "255", "255", "0"],
                              ["cyaan (groen + blauw)", "0", "255", "255"], ["magenta (rood + blauw)", "255", "0", "255"],
                              ["grijs", "128", "128", "128"], ["oranje", "255", "165", "0"]],
                },
                let_op=[
                    "Schrijf `breedte` en `hoogte`, geen vaste getallen.",
                    "`np.zeros((hoogte, breedte))`: eerst de hoogte.",
                    "Wit is 255 in **alle drie** de matrices.",
                    "Vraagt de opgave invoer, gebruik dan `int(input(...))`.",
                ],
                test=[
                    tv("Welke slice kleurt de **onderste helft** van de afbeelding rood?", "`r_out[hoogte // 2:, :] = 255`"),
                    tv("Welke kleur is (255, 0, 255)?", "magenta"),
                    tv("Een verticale as van **25** pixels dik ligt gecentreerd rond kolom 700. Welke kolommen? Schrijf als slice.", "`688:713` (12 links, de kolom zelf, 12 rechts)"),
                    tv("Wat doet deze code op een zwarte afbeelding?", "Ze maakt de bovenste helft geel en kleurt daarna een vierkant van 20 × 20 linksboven rood: daar wordt groen terug 0.",
                       code="""
                       r_out[:hoogte // 2, :] = 255
                       g_out[:hoogte // 2, :] = 255
                       g_out[0:20, 0:20] = 0
                       """),
                ],
            ),
        ],
    },
    {
        "titel": "Deel 3: Theorie",
        "uitleg": "Voor deel A (4 punten): korte vragen, het antwoord is een getal of één begrip. Een vorig examen staat als oefenexamen in de app.",
        "hoofdstukken": [
            hst(
                "bits", "Bits, bytes en talstelsels", ["theorie-data", "examen-a"], "boek 19.1 en 10.7", A,
                [
                    ("bit", "De kleinste eenheid: 0 of 1."),
                    ("byte", "8 bits. Een byte heeft 2⁸ = 256 waarden: 0 tot en met 255."),
                    ("2ⁿ", "Met n bits maak je 2ⁿ verschillende waarden."),
                    ("KB, MB, GB", "Kilo-, mega-, gigabyte. Soms is 1 KB = 1000 bytes, soms 1024 (dan eigenlijk een KiB). Kijk welke afspraak de prof gebruikt."),
                    ("binair", "Talstelsel 2. De posities zijn van rechts naar links 1, 2, 4, 8, 16, 32, 64, 128."),
                    ("binair → decimaal", "Tel de posities op waar een 1 staat: 10001101 = 128 + 8 + 4 + 1 = 141."),
                    ("decimaal → binair", "Trek telkens de grootste macht van 2 af die past (209 = 128 + 64 + 16 + 1 → 1101 0001), of deel door 2 en lees de resten van onder naar boven."),
                    ("hexadecimaal", "Talstelsel 16: 0 tot 9 en A (10) tot F (15). De posities zijn 1, 16, 256, 4096."),
                    ("hex → decimaal", "3A7 = 3 × 256 + 10 × 16 + 7 = 935."),
                    ("decimaal → hex", "Deel door 16 en lees de resten van onder naar boven: 200 = 12 × 16 + 8 → C8."),
                    ("hex ↔ binair", "Elk hexcijfer is precies **4 bits**: D9 = 1101 1001. Andersom: knip in groepjes van 4 vanaf rechts."),
                    ("in Python", "`0b1101` (binair), `0x2F` (hex), `bin(13)`, `hex(255)`, `int(\"3A7\", 16)`, `int(\"1101\", 2)`."),
                    ("bitsgewijs", "`&` (en), `|` (of), `^` (xor: verschillend), `<<` (maal 2ⁿ), `>>` (gedeeld door 2ⁿ)."),
                ],
                [
                    """
                    print(int("3A7", 16), int("10001101", 2))
                    print(bin(209), hex(255), 0xD9)
                    print(format(0xD9, "08b"), 12 & 10, 12 | 10, 5 << 1)
                    """,
                ],
                tabel={
                    "kop": ["hex", "dec", "bin", "", "hex", "dec", "bin"],
                    "rijen": [[format(i, "X"), str(i), format(i, "04b"), "", format(i + 8, "X"), str(i + 8), format(i + 8, "04b")] for i in range(8)],
                },
                let_op=[
                    "Schrijf binaire getallen in groepjes van 4: zo zet je ze makkelijk om naar hex.",
                    "Vergeet de nullen vooraan niet bij een hexcijfer: 7 = **0111**.",
                ],
                test=[
                    tv("Zet 101101 (binair) om naar decimaal.", str(0b101101)),
                    tv("Zet 77 om naar binair.", format(77, "b")),
                    tv("Zet B4 (hex) om naar decimaal.", str(0xB4)),
                    tv("Zet 1110 0101 (binair) om naar hex.", format(0b11100101, "X")),
                    tv("Hoeveel waarden kan je maken met 12 bits?", str(2 ** 12)),
                ],
            ),
            hst(
                "tekens", "Tekens: ASCII en UTF-8", ["theorie-data"], "boek 10.7 en 19.1", A,
                [
                    ("ASCII", "Een **7-bits** code voor **128** tekens. Spatie = 32, `\"0\"` = 48, `\"A\"` = 65, `\"a\"` = 97. 0 tot 31 zijn controletekens (zoals een nieuwe regel)."),
                    ("volgorde", "Cijfers < hoofdletters < kleine letters. Een kleine letter is 32 meer dan de hoofdletter."),
                    ("Unicode", "Geeft **elk** teken van elke taal een nummer."),
                    ("UTF-8", "Slaat Unicode op in bytes: een ASCII-teken in **1 byte** (begint met 0); andere tekens in **2 tot 4 bytes**. De eerste byte begint met 110, 1110 of 11110 (evenveel enen als bytes), elke volgende met **10**."),
                    ("voorbeelden", "`é` 2 bytes, `€` 3 bytes, een emoji 4 bytes. Een UTF-8-tekst met alleen ASCII is gewoon ASCII."),
                    ("ord en chr", "`ord(\"A\")` is 65, `chr(97)` is `\"a\"`."),
                ],
                [
                    """
                    print(ord("A"), ord("a"), ord("0"), chr(66))
                    for teken in ["A", "é", "€"]:
                        print(teken, len(teken.encode("utf-8")), "byte(s)")
                    """,
                ],
                test=[
                    tv("Wat is `ord(\"a\") - ord(\"A\")`?", "32"),
                    tv("Hoeveel bytes neemt `€` in UTF-8?", "3"),
                    tv("Met welke bits begint een **vervolgbyte** in UTF-8?", "10"),
                ],
            ),
            hst(
                "computer", "De computer en zijn geheugen", ["theorie-systeem", "examen-a"], "hoorcollege 3 · boek 15.1", A,
                [
                    ("processor (CPU)", "Voert de instructies uit, miljarden per seconde (kloksnelheid in GHz). Meerdere **kernen** werken tegelijk."),
                    ("cache", "Klein en **zeer snel** geheugen in of naast de processor (L1, L2, L3). Bewaart vaak gebruikte gegevens en instructies, zodat de processor niet naar het tragere werkgeheugen moet."),
                    ("werkgeheugen (RAM)", "Snel geheugen voor de programma's en gegevens die nu gebruikt worden. **Vluchtig**: zonder stroom is het leeg."),
                    ("opslag", "SSD of harde schijf: bewaart **blijvend**, maar is trager."),
                    ("geheugenhiërarchie", "Registers → cache → RAM → opslag: van snel, klein en duur naar traag, groot en goedkoop."),
                    ("moederbord en bus", "Verbinden alle onderdelen."),
                    ("invoer en uitvoer (I/O)", "Toetsenbord, muis, scherm, netwerk, ..."),
                    ("besturingssysteem", "Beheert de onderdelen, de bestanden en de programma's die draaien."),
                ],
                test=[
                    tv("Welk geheugen verliest zijn inhoud als de stroom uitvalt?", "het werkgeheugen (RAM); de cache trouwens ook"),
                    tv("Welk geheugen is klein en zeer snel, en bewaart vaak gebruikte gegevens voor de processor?", "cache"),
                ],
            ),
            hst(
                "media", "Geluid en beeld digitaliseren", ["theorie-systeem"], "hoorcollege 8 en 9", A,
                [
                    ("sampling", "Een geluidsgolf heel vaak **meten**."),
                    ("samplefrequentie", "Metingen per seconde, in hertz (Hz). Een cd: 44 100 Hz."),
                    ("bitdiepte", "Bits per meting. Een cd: 16 bits, dus 2¹⁶ = 65 536 niveaus."),
                    ("kanalen", "1 voor mono, 2 voor stereo."),
                    ("grootte geluid", "frequentie × bitdiepte × kanalen × seconden ÷ 8 bytes."),
                    ("Nyquist", "De samplefrequentie moet minstens **twee keer** de hoogste frequentie zijn. Mensen horen tot ongeveer 20 kHz, daarom 44,1 kHz."),
                    ("pixel", "Een afbeelding is een matrix van pixels: breedte × hoogte."),
                    ("grijswaarden", "1 byte per pixel: 0 (zwart) tot 255 (wit)."),
                    ("RGB", "3 bytes per pixel (rood, groen, blauw), samen 256³ ≈ 16,7 miljoen kleuren."),
                    ("grootte beeld", "breedte × hoogte × bytes per pixel, zonder compressie."),
                    ("compressie", "Een bestand kleiner maken. Zonder verlies (zoals PNG) of met verlies (zoals JPEG of MP3)."),
                ],
                [
                    """
                    frequentie, bitdiepte, kanalen, seconden = 44100, 16, 2, 60
                    print(frequentie * bitdiepte * kanalen * seconden // 8, "bytes geluid")
                    breedte, hoogte = 1920, 1080
                    print(breedte * hoogte * 3, "bytes beeld")
                    """,
                ],
                test=[
                    tv("Hoeveel bytes is 1 seconde cd-audio (44 100 Hz, 16 bits, stereo)?", str(44100 * 16 * 2 // 8)),
                    tv("Hoeveel bytes is een RGB-afbeelding van 100 × 50 pixels, zonder compressie?", str(100 * 50 * 3)),
                    tv("Je wil tonen tot 8 kHz opnemen. Welke samplefrequentie heb je minstens nodig?", "16 kHz (16 000 Hz)"),
                ],
            ),
            hst(
                "paswoorden", "Paswoorden en hashing", ["theorie-rest", "examen-a"], "hoorcollege 10", A,
                [
                    ("hashfunctie", "Maakt van elke tekst een code met **vaste lengte**. Dezelfde invoer geeft altijd dezelfde hash, een kleine wijziging een totaal andere, en je kan **niet terugrekenen**."),
                    ("paswoord bewaren", "Een website bewaart de **hash**, nooit het paswoord. Bij het inloggen vergelijkt ze de hash van wat je typt."),
                    ("salt", "Willekeurige tekst per gebruiker, toegevoegd vóór het hashen. Gelijke paswoorden krijgen zo een andere hash, en **rainbow tables** (vooraf berekende hashes) werken niet meer."),
                    ("brute force", "Alle mogelijkheden proberen: (aantal tekens)^(lengte). 62 tekens = 26 kleine letters + 26 hoofdletters + 10 cijfers."),
                    ("woordenboekaanval", "Eerst bestaande woorden en bekende paswoorden proberen."),
                    ("rekenen met verhoudingen", "k tekens langer: (aantal tekens)^k keer langer. Een computer die s keer sneller is: s keer korter. Voorbeeld: 1 minuut, 2 tekens langer uit 62, 1000 keer sneller: 1 × 62² ÷ 1000 = 3,844 minuten."),
                    ("kans op nulbits", "Elke bit is 0 met kans ½. De kans dat de eerste n bits allemaal 0 zijn: **1 / 2ⁿ**."),
                    ("bitcoin-mining", "Zoek een invoer waarvan de hash met genoeg nullen begint (proof of work): gemiddeld 2ⁿ pogingen."),
                    ("2FA", "Tweestapsverificatie: naast het paswoord nog een tweede bewijs, zoals een code op je gsm."),
                ],
                [
                    """
                    print(10 ** 4, 26 ** 3, 62 ** 2)
                    tijd = 1 * 62 ** 2 / 1000
                    print(tijd, "minuten")
                    print(2 ** 10)
                    """,
                ],
                test=[
                    tv("Hoeveel pincodes van 4 cijfers bestaan er?", "10 000"),
                    tv("Kraken duurt 1 minuut. Het paswoord wordt **1** teken langer (alfabet van 62) en de computer is **100 keer** sneller. Hoe lang duurt het nu?", "62 ÷ 100 = 0,62 minuten"),
                    tv("Wat is de kans dat de eerste 8 bits van een hash allemaal 0 zijn?", "1/2⁸ = 1/256"),
                    tv("Waarom gebruikt men een salt?", "Zodat gelijke paswoorden een andere hash krijgen en vooraf berekende tabellen (rainbow tables) niet werken."),
                ],
            ),
            hst(
                "complexiteit", "Complexiteit en zoeken", ["theorie-rest"], "hoorcollege 11", A,
                [
                    ("complexiteit", "Hoe het aantal stappen groeit als de invoer (grootte n) groter wordt. Je schrijft het met de **O-notatie**."),
                    ("O(1)", "Constant: een element met een index, of een key in een dictionary opzoeken."),
                    ("O(log n)", "Binair zoeken."),
                    ("O(n)", "Lineair: één loop over alle elementen (zoeken, som, maximum, `in` bij een list)."),
                    ("O(n log n)", "Goede sorteeralgoritmen."),
                    ("O(n²)", "Kwadratisch: twee geneste loops over alle elementen."),
                    ("O(2ⁿ)", "Exponentieel: bijvoorbeeld de naïeve recursieve Fibonacci."),
                    ("verdubbelen", "n twee keer zo groot: O(n) duurt 2 keer zo lang, O(n²) **4** keer, O(log n) maar één stap meer."),
                    ("lineair zoeken", "Element per element: in het slechtste geval n stappen."),
                    ("binair zoeken", "Alleen in een **gesorteerde** list: kijk in het midden en gooi telkens de helft weg. Ongeveer log₂(n) stappen: 1024 elementen → 10 stappen."),
                ],
                test=[
                    tv("Een O(n²)-algoritme doet 3 seconden over 1000 elementen. Hoe lang ongeveer over 3000?", "3² × 3 = 27 seconden"),
                    tv("Hoeveel stappen heeft binair zoeken ongeveer nodig in een gesorteerde list van 1 miljoen elementen?", "ongeveer 20 (2²⁰ ≈ 1 miljoen)"),
                    tv("Wat is de complexiteit van twee geneste loops die elk over alle n elementen lopen?", "O(n²)"),
                ],
            ),
            hst(
                "ai", "AI en taalmodellen", ["theorie-rest"], "hoorcollege 12", A,
                [
                    ("LLM", "Een *large language model*: getraind op enorm veel tekst. Het voorspelt telkens het **volgende stukje tekst** (een **token**)."),
                    ("hallucinatie", "Een antwoord dat overtuigend klinkt maar niet klopt."),
                    ("vibe coding", "Code laten schrijven door AI op basis van een beschrijving, zonder ze zelf goed te lezen. Risico's: fouten die je niet ziet, beveiligingslekken, en je leert zelf niet programmeren."),
                    ("waarom op papier", "Op het examen moet je zelf code kunnen lezen en schrijven, zonder computer of AI."),
                ],
                test=[
                    tv("Wat doet een LLM in essentie?", "Het voorspelt telkens het volgende stukje tekst (token)."),
                    tv("Wat is een hallucinatie van een AI-model?", "Een antwoord dat overtuigend klinkt maar fout is."),
                ],
            ),
            hst(
                "veiligheid", "Beveiliging, softwareontwikkeling en regels", ["examen-a"], "vorig examen · algemene kennis", A,
                [
                    ("firewall", "Controleert het **netwerkverkeer** en blokkeert verbindingen volgens vooraf ingestelde regels."),
                    ("antivirus", "Zoekt kwaadaardige bestanden en programma's."),
                    ("defense in depth", "Gelaagde beveiliging: **meerdere, overlappende lagen**, zodat het falen van één maatregel niet meteen tot een geslaagde aanval leidt."),
                    ("phishing", "Een valse mail of website die je gegevens probeert te stelen."),
                    ("malware en ransomware", "Kwaadaardige software. Ransomware versleutelt je bestanden en vraagt losgeld."),
                    ("encryptie", "Gegevens versleutelen, zodat alleen wie de sleutel heeft ze kan lezen."),
                    ("software-analist", "Zoekt uit wat de klant nodig heeft en legt de **eisen** vast."),
                    ("functionele eis", "**Wat** het systeem moet doen (een bestelling plaatsen)."),
                    ("niet-functionele eis", "**Hoe goed** het dat moet doen: snelheid, veiligheid, gebruiksgemak."),
                    ("software-architect", "Bepaalt en bewaakt de **structuur** en de **technische keuzes**, zodat het systeem aan de eisen voldoet."),
                    ("ontwikkelaar en tester", "De ontwikkelaar schrijft de code, de tester controleert of ze werkt zoals gevraagd."),
                    ("CE-markering", "Het product voldoet aan de **Europese** eisen voor veiligheid, gezondheid en milieu, en mag vrij verhandeld worden in de EU."),
                    ("doorgekruiste vuilnisbak", "Elektronica hoort niet bij het gewone afval: apart inzamelen en recycleren."),
                    ("GDPR (AVG)", "De Europese privacywet over het verzamelen en bewaren van persoonsgegevens."),
                ],
                let_op=[
                    "Deze begrippen stonden niet in het leerstofoverzicht, maar wel op een vorig examen. Vraag na welke er nog in de hoorcolleges aan bod kwamen.",
                ],
                test=[
                    tv("Hoe heet het systeem dat netwerkverkeer blokkeert volgens vooraf ingestelde regels?", "firewall"),
                    tv("Is \"de website toont het resultaat binnen 2 seconden\" een functionele of een niet-functionele eis?", "niet-functioneel (het gaat over hoe goed, niet over wat)"),
                    tv("Wie bewaakt de structuur en de technische keuzes van een softwaresysteem?", "de software-architect"),
                    tv("Welke markering betekent dat een product aan de Europese eisen voldoet?", "de CE-markering"),
                ],
            ),
        ],
    },
    {
        "titel": "Bijlage: extra (geen examenstof)",
        "uitleg": "Deze onderwerpen staan in het boek, maar niet in het leerstofoverzicht van de prof. Je mag ze overslaan.",
        "hoofdstukken": [
            hst(
                "extra", "Recursie, sets en exceptions", ["recursie", "sets", "exceptions"], "boek H9, 14 en 17", "extra",
                [
                    ("recursie", "Een functie die zichzelf aanroept. Ze heeft een **basisgeval** dat stopt, en elke aanroep moet dichter bij dat basisgeval komen."),
                    ("set", "Een verzameling zonder dubbels en zonder volgorde: `{1, 2, 3}`. `add`, `remove`, `|` (unie), `&` (doorsnede), `-` (verschil)."),
                    ("exception", "Een fout tijdens het uitvoeren. Opvangen met `try: ... except ValueError: ...`; `else` als er geen fout was, `finally` altijd. Zelf een fout maken met `raise`."),
                ],
                [
                    """
                    def faculteit(n):
                        if n <= 1:
                            return 1
                        return n * faculteit(n - 1)

                    print(faculteit(5))
                    print({1, 2, 2, 3} | {3, 4}, {1, 2, 3} & {2, 5})
                    try:
                        getal = int("abc")
                    except ValueError:
                        print("Dat is geen getal")
                    """,
                ],
            ),
        ],
    },
]

CHECKLIST = [
    "Lees elke vraag twee keer en onderstreep wat er precies gevraagd wordt.",
    "Bij code lezen: maak een variabelentabel en volg de code regel per regel.",
    "Bij een algoritme: schrijf eerst een klein voorbeeld uit, splits in functies, test daarna met je voorbeeld.",
    "Dubbele punt na `def`, `if`, `elif`, `else`, `for` en `while`; alles in een blok even ver ingesprongen.",
    "`int(input(...))` als je met invoer wil rekenen; `return` als er \"teruggeven\" staat.",
    "Beeldverwerking: eerst de rij (y), dan de kolom (x); `breedte` en `hoogte` in plaats van vaste getallen.",
    "Weet je een stuk niet? Schrijf de rest toch: er zijn deelpunten.",
    "Je cheat sheet ligt naast je: gebruik hem voor de namen van functies en methodes.",
]
