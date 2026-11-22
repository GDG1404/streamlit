from helpers import les, voorspel, keuze, fout, aanvullen, schrijf

SLEUTEL_CODE = """sleutel = {
    '&': 'n',
    '@': 'a',
    '€': 'e',
    '0': 'o',
    '!': 'i',
    'g': 'd',
    'd': 'g',
    'H': 'f',
    'w': 'b',
}"""

PUNTEN_CODE = """puntenlijst = [
    {"naam": "Jan", "familienaam": "Janssen", "score": 15},
    {"naam": "William", "familienaam": "Williamson", "score": 6},
    {"naam": "Bill", "familienaam": "Beaux", "score": 11},
    {"naam": "Amy", "familienaam": "Stake", "score": 19},
    {"naam": "Miss", "familienaam": "Chin", "score": None},
]
boodschap = {
    0: ["Edde gij gestudeerd? ", "Je bent niet geslaagd."],
    10: ["Geslaagd, ", "Met de hakken over de sloot."],
    14: ["Proficiat, ", "Doe zo verder!"],
    18: ["Uitmuntend, ", "Heel goed gedaan!"],
    None: ["Beste ", "Maak een afspraak om de test in te halen."],
}"""

PUNTEN_UITVOER = "\n".join([
    "Proficiat, Jan Janssen. Doe zo verder! Jouw score is 15 op 20.",
    "Edde gij gestudeerd? William Williamson. Je bent niet geslaagd. Jouw score is 6 op 20.",
    "Geslaagd, Bill Beaux. Met de hakken over de sloot. Jouw score is 11 op 20.",
    "Uitmuntend, Amy Stake. Heel goed gedaan! Jouw score is 19 op 20.",
    "Beste Miss Chin. Maak een afspraak om de test in te halen.",
])

NIVEAU = {
    "key": "labo4",
    "titel": "Labo 4 op papier",
    "kort": "functies, strings, dictionaries",
    "hoofdstuk": "10 en 13 · labo 4",
    "spiek": ["def", "string-ops", "dict-ops"],
    "doel": "De oefeningen van labo 4 opnieuw maken, nu op papier zoals op het examen.",
    "uitleg": [
        les(
            "Twee patronen uit labo 4",
            """
            Bijna alle opgaves van labo 4 gebruiken één van deze twee patronen:
            - **Een nieuwe string opbouwen.** Strings zijn onveranderbaar, dus je begint
              met `nieuw = ""` en plakt er in een loop teken per teken iets aan met `+=`.
            - **Een dictionary als vertaaltabel.** `sleutel.get(teken, teken)` geeft de
              vertaling van een teken, of het teken zelf als het niet in de tabel staat.

            Een dictionary **omdraaien** (waarde wordt key en omgekeerd) doe je met een loop
            over `items()`.
            """,
            """
            sleutel = {"a": "@", "e": "€"}
            omgekeerd = {}
            for k, v in sleutel.items():
                omgekeerd[v] = k
            nieuw = ""
            for teken in "b€@n":
                nieuw += omgekeerd.get(teken, teken)
            print(omgekeerd)
            print(nieuw)
            """,
        ),
    ],
    "oefeningen": [
        schrijf(
            """
            Schrijf een functie `gemeenschappelijke_letters(woord_1, woord_2)` die een **nieuwe
            string** teruggeeft met de letters die in beide woorden voorkomen, elke letter maar één
            keer, in de volgorde van het eerste woord. Hoofdletters en kleine letters zijn verschillend.
            `gemeenschappelijke_letters("peer", "perfect")` geeft `"per"`.
            """,
            """
            def gemeenschappelijke_letters(woord_1, woord_2):
                resultaat = ""
                for letter in woord_1:
                    if letter in woord_2 and letter not in resultaat:
                        resultaat += letter
                return resultaat
            """,
            "Met `letter not in resultaat` voorkom je dat een letter twee keer meegeteld wordt.",
            tests=[("gemeenschappelijke_letters('peer', 'perfect')", "per"),
                   ("gemeenschappelijke_letters('een', 'peer')", "e"),
                   ("gemeenschappelijke_letters('abc', 'xyz')", ""),
                   ("gemeenschappelijke_letters('Aap', 'aap')", "ap")],
            start="def gemeenschappelijke_letters(woord_1, woord_2):",
            boek="Labo 4, oefening 1",
        ),
        schrijf(
            """
            Schrijf een functie `get_schone_string(zin)` die een nieuwe string teruggeeft waarin elk
            teken dat geen letter (a tot z of A tot Z) is, vervangen is door een spatie.
            `get_schone_string("Waarom5wordt(er%in*oktoberéal&kerstversiering§verkocht")` geeft
            `"Waarom wordt er in oktober al kerstversiering verkocht"`.
            """,
            """
            def get_schone_string(zin):
                nieuw = ""
                for teken in zin:
                    if ("a" <= teken <= "z") or ("A" <= teken <= "Z"):
                        nieuw += teken
                    else:
                        nieuw += " "
                return nieuw
            """,
            """
            Gebruik de vergelijkingen uit de tip van het labo: `teken >= "a" and teken <= "z"`, en
            hetzelfde voor hoofdletters. Let op: `isalpha()` zou de `é` als letter laten staan,
            terwijl de opgave er een spatie van wil.
            """,
            tests=[("get_schone_string('Waarom5wordt(er%in*oktoberéal&kerstversiering§verkocht')",
                    "Waarom wordt er in oktober al kerstversiering verkocht"),
                   ("get_schone_string('ph@t l00t')", "ph t l  t"),
                   ("get_schone_string('ABCxyz')", "ABCxyz")],
            start="def get_schone_string(zin):",
            boek="Labo 4, oefening 2",
        ),
        schrijf(
            """
            Schrijf een functie `decoder(geheim, sleutel)` die elk teken van de string vervangt
            volgens de dictionary `sleutel` (tekens die er niet in staan, blijven gewoon staan).
            Schrijf daarna `encoder(boodschap, sleutel)`: die draait de sleutel eerst om en gebruikt
            dan `decoder()`.
            `decoder("k0HH!€ !s wl!jkw@@r h€t €cht€ vl0€!w@r€ d0ug", sleutel)` geeft
            `"koffie is blijkbaar het echte vloeibare goud"`.
            """,
            SLEUTEL_CODE + """

def decoder(geheim, sleutel):
    resultaat = ""
    for teken in geheim:
        resultaat += sleutel.get(teken, teken)
    return resultaat

def encoder(boodschap, sleutel):
    omgekeerd = {}
    for k, v in sleutel.items():
        omgekeerd[v] = k
    return decoder(boodschap, omgekeerd)
""",
            """
            `sleutel.get(teken, teken)` is de kern: de vertaling als die bestaat, anders het teken
            zelf. Zonder `get` schrijf je `if teken in sleutel: ... else: ...`.
            """,
            tests=[("decoder('k0HH!€ !s wl!jkw@@r h€t €cht€ vl0€!w@r€ d0ug', sleutel)",
                    "koffie is blijkbaar het echte vloeibare goud"),
                   ("encoder('Dit is een idioot wachtwoord!', sleutel)", "D!t !s €€& !g!00t w@chtw00rg!"),
                   ("decoder(encoder('gaan', sleutel), sleutel)", "gaan")],
            start=SLEUTEL_CODE + "\n\ndef decoder(geheim, sleutel):",
            boek="Labo 4, oefening 3",
        ),
        schrijf(
            """
            Schrijf een functie `splits_woord(dier)` die een woord splitst in een **prefix** (alle
            medeklinkers aan het begin) en een **suffix** (vanaf de eerste klinker a, e, i, o, u) en
            een dictionary teruggeeft: `splits_woord("schaap")` geeft `{"prefix": "sch", "suffix": "aap"}`.
            Schrijf dan `nieuwe_kruising(dier_1, dier_2)` die de prefix van het eerste dier en de
            suffix van het tweede aan elkaar plakt, met behulp van `splits_woord()`.
            `nieuwe_kruising("leeuw", "tijger")` geeft `"lijger"`.
            """,
            """
            def splits_woord(dier):
                i = 0
                while i < len(dier) and dier[i] not in "aeiou":
                    i += 1
                return {"prefix": dier[:i], "suffix": dier[i:]}

            def nieuwe_kruising(dier_1, dier_2):
                return splits_woord(dier_1)["prefix"] + splits_woord(dier_2)["suffix"]
            """,
            """
            Zoek de index van de eerste klinker met een while loop; let erop dat je niet voorbij het
            einde van het woord gaat. Daarna knip je met slices: `dier[:i]` en `dier[i:]`.
            """,
            tests=[("splits_woord('schaap')", {"prefix": "sch", "suffix": "aap"}),
                   ("nieuwe_kruising('leeuw', 'tijger')", "lijger"),
                   ("nieuwe_kruising('grizzly', 'polar')", "grolar"),
                   ("nieuwe_kruising('geit', 'schaap')", "gaap")],
            start="def splits_woord(dier):",
            boek="Labo 4, oefening 4",
        ),
        schrijf(
            """
            Gegeven de list `puntenlijst` (een dictionary per student) en de dictionary `boodschap`
            (de code staat al klaar). Schrijf een hoofdprogramma dat voor elke student één regel
            toont. Kies de boodschap met de **hoogste grens die de score haalt** (0, 10, 14 of 18);
            is de score `None`, gebruik dan `boodschap[None]` en toon geen score. Bijvoorbeeld:
            `Proficiat, Jan Janssen. Doe zo verder! Jouw score is 15 op 20.`
            """,
            PUNTEN_CODE + """

for student in puntenlijst:
    score = student["score"]
    if score is None:
        grens = None
    else:
        grens = 0
        for g in [10, 14, 18]:
            if score >= g:
                grens = g
    begin, einde = boodschap[grens]
    tekst = begin + student["naam"] + " " + student["familienaam"] + ". " + einde
    if score is not None:
        tekst += " Jouw score is " + str(score) + " op 20."
    print(tekst)
""",
            """
            Loop over de grenzen van klein naar groot en onthoud de laatste die de score haalt.
            `None` behandel je eerst apart: `None >= 10` geeft een TypeError.
            """,
            ptests=[([], PUNTEN_UITVOER)],
            start=PUNTEN_CODE,
            boek="Labo 4, oefening 5",
            uitdaging=True,
        ),
        schrijf(
            """
            Schrijf een functie `decoder(tekening, teken)` die een gecodeerde tekening ontcijfert.
            Elke regel is gecodeerd door het eerste en het tweede deel te wisselen rond het teken:
            de regel `456789#123` was oorspronkelijk `123456789`. De functie geeft de hele originele
            tekening terug (regels gescheiden door `\\n`).
            """,
            """
            def decoder(tekening, teken):
                regels = []
                for regel in tekening.split("\\n"):
                    delen = regel.split(teken)
                    regels.append(delen[1] + delen[0])
                return "\\n".join(regels)
            """,
            """
            Eerst de tekening opsplitsen in regels met `split("\\n")`, dan elke regel splitsen aan het
            teken en de twee delen omwisselen, en op het einde alles weer samenvoegen met `join`.
            In het labo lees je de tekening eerst uit een bestand met `file.read()`; op het examen
            moet je geen algoritme met bestanden schrijven.
            """,
            tests=[("decoder('456789#123', '#')", "123456789"),
                   ("decoder('cd#ab\\nfg#e', '#')", "abcd\nefg"),
                   ("decoder('-.#  .', '#')", "  .-.")],
            start="def decoder(tekening, teken):",
            boek="Labo 4, oefening 6",
        ),
    ],
}
