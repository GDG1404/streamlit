from helpers import les, voorspel, keuze, fout, aanvullen, schrijf

LIJST2 = "[[12, 40, 8, 20, 7], [10, 4, 3, 20, 40]]"

NIVEAU = {
    "key": "labo3",
    "titel": "Labo 3 op papier",
    "kort": "priemgetallen, functies, lists, tuples, 2D-lists",
    "hoofdstuk": "7, 8, 11 en 12 · labo 3",
    "spiek": ["def", "list-ops", "indexing", "for"],
    "doel": "De oefeningen van labo 3 opnieuw maken op papier, en leren werken met een 2D-list (een matrix).",
    "uitleg": [
        les(
            "Een 2D-list (matrix) doorlopen",
            """
            Een **2D-list** is een list van rijen; elke rij is zelf een list. Een element
            haal je op met `m[rij][kolom]`:
            - het aantal rijen is `len(m)`
            - het aantal kolommen is `len(m[0])` (de lengte van één rij)

            Om **elk** element te bezoeken én te weten waar het staat, gebruik je twee
            geneste loops over de indexen. Dit patroon is de basis van beeldverwerking:
            een afbeelding is ook een matrix (van pixels).
            """,
            f"""
            lijst2 = {LIJST2}
            print(len(lijst2), len(lijst2[0]))
            for rij in range(len(lijst2)):
                for kolom in range(len(lijst2[0])):
                    if lijst2[rij][kolom] == 40:
                        print("40 op rij", rij, "kolom", kolom)
            """,
            papier="Teken de matrix op papier als een tabel met de rij- en kolomnummers erbij.",
        ),
    ],
    "oefeningen": [
        schrijf(
            """
            Lees een grenswaarde in en toon alle priemgetallen tot en met die grenswaarde, op één
            regel, gescheiden door een spatie. Gebruik **geen** lists.
            Bij 30 verschijnt: `2 3 5 7 11 13 17 19 23 29`
            """,
            """
            grens = int(input("Geef een grenswaarde in : "))
            eerste = True
            for getal in range(2, grens + 1):
                priem = True
                for d in range(2, getal):
                    if getal % d == 0:
                        priem = False
                        break
                if priem:
                    if not eerste:
                        print(" ", end="")
                    print(getal, end="")
                    eerste = False
            print()
            """,
            """
            Een loop over alle getallen, en daarin de priemtest uit labo 2 (een tweede, geneste loop).
            Met `eerste` zorg je dat er geen spatie vóór het eerste getal komt.
            """,
            ptests=[(["30"], "2 3 5 7 11 13 17 19 23 29"), (["10"], "2 3 5 7"), (["2"], "2")],
            verboden=["["],
            boek="Labo 3, oefening 1",
        ),
        schrijf(
            """
            Schrijf een functie `is_priem(getal)` die `True` teruggeeft als het getal een priemgetal
            is, en anders `False`. Het hoofdprogramma uit het labo gebruikt ze zo:
            `for getal in range(1, grens + 1): if is_priem(getal): print(getal)`.
            Let op: 1 is geen priemgetal.
            """,
            """
            def is_priem(getal):
                if getal < 2:
                    return False
                for d in range(2, getal):
                    if getal % d == 0:
                        return False
                return True
            """,
            """
            Zodra je een deler vindt, mag je meteen `return False` doen. Pas **na** de loop weet je
            zeker dat er geen deler was: dan `return True`.
            """,
            tests=[("is_priem(1)", False), ("is_priem(2)", True), ("is_priem(9)", False),
                   ("is_priem(29)", True), ("is_priem(0)", False)],
            start="def is_priem(getal):",
            boek="Labo 3, oefening 2",
        ),
        schrijf(
            """
            Lees een hoogte in en teken met sterretjes een kerstboom, met een **geneste for loop**.
            Rij 1 heeft 1 sterretje, rij 2 heeft 3, rij 3 heeft 5, ... en elke rij staat in het midden.
            Bij hoogte 3:
            - `  *` (2 spaties en 1 sterretje)
            - ` ***` (1 spatie en 3 sterretjes)
            - `*****` (5 sterretjes)
            """,
            """
            hoogte = int(input("Geef een hoogte in : "))
            for rij in range(hoogte):
                for i in range(hoogte - 1 - rij):
                    print(" ", end="")
                for i in range(2 * rij + 1):
                    print("*", end="")
                print()
            """,
            """
            Per rij eerst `hoogte - 1 - rij` spaties en dan `2 * rij + 1` sterretjes. Reken het op
            papier na voor rij 0, 1 en 2. Het lege `print()` springt naar de volgende regel.
            """,
            ptests=[(["3"], "  *\n ***\n*****"), (["1"], "*"),
                    (["5"], "\n".join(" " * (5 - 1 - r) + "*" * (2 * r + 1) for r in range(5)))],
            boek="Labo 3, oefening 3",
        ),
        schrijf(
            """
            Een getal is **perfect** als de som van zijn delers (zonder het getal zelf) gelijk is aan
            het getal. 6 is perfect: 1 + 2 + 3 = 6. Schrijf een functie `is_perfect(getal)` die
            `True` of `False` teruggeeft.
            """,
            """
            def is_perfect(getal):
                som = 0
                for d in range(1, getal):
                    if getal % d == 0:
                        som += d
                return som == getal and getal > 0
            """,
            "Tel alle delers van 1 tot (niet met) het getal op, en vergelijk de som met het getal.",
            tests=[("is_perfect(6)", True), ("is_perfect(28)", True), ("is_perfect(12)", False),
                   ("is_perfect(496)", True), ("is_perfect(1)", False)],
            start="def is_perfect(getal):",
            boek="Labo 3, oefening 4",
        ),
        schrijf(
            """
            Lees een grenswaarde in en toon alle perfecte getallen **kleiner dan** die grens, elk op
            een eigen regel. Schrijf (opnieuw) de functie `is_perfect()` en gebruik ze.
            Bij 1000 verschijnen 6, 28 en 496.
            """,
            """
            def is_perfect(getal):
                som = 0
                for d in range(1, getal):
                    if getal % d == 0:
                        som += d
                return som == getal and getal > 0

            grens = int(input("Grenswaarde: "))
            for getal in range(1, grens):
                if is_perfect(getal):
                    print(getal)
            """,
            "Eerst de functie, dan het hoofdprogramma dat ze voor elk getal aanroept.",
            ptests=[(["1000"], "6\n28\n496"), (["30"], "6\n28"), (["6"], "")],
            boek="Labo 3, oefening 4",
        ),
        voorspel(
            """
            lijst1 = [12, 40, 8, 20, 7]
            print(lijst1)
            print(len(lijst1), lijst1[2])
            lijst1[1] = 4
            lijst1.append(3)
            print(len(lijst1))
            print(min(lijst1), max(lijst1), sum(lijst1))
            for x in lijst1:
                print(x)
            """,
            """
            Na `lijst1[1] = 4` en `append(3)` is de list `[12, 4, 8, 20, 7, 3]`: 6 elementen,
            minimum 3, maximum 20 (de 40 is vervangen!) en som 54.
            """,
            boek="Labo 3, oefening 5",
        ),
        keuze(
            "Wat gebeurt er bij de laatste instructie?",
            [
                "tuple1 wordt (12, 4, 8, 20, 7, 'John', 10.2)",
                "Een fout (TypeError): een tuple kan je niet veranderen",
                "Een fout (IndexError): index 1 bestaat niet",
                "Er gebeurt niets",
            ],
            1,
            "Een tuple is onveranderbaar. Wil je een andere waarde, dan maak je een nieuwe tuple of gebruik je een list.",
            code="""
            tuple1 = (12, 40, 8, 20, 7, 'John', 10.2)
            print(len(tuple1), tuple1[2])
            tuple1[1] = 4
            """,
            boek="Labo 3, oefening 6",
        ),
        schrijf(
            f"""
            Gegeven `lijst2 = {LIJST2}`. Toon de matrix rij per rij, met een spatie tussen de waarden,
            en daarna het aantal rijen en het aantal kolommen:
            - `12 40 8 20 7`
            - `10 4 3 20 40`
            - `Rijen : 2`
            - `Kolommen : 5`
            """,
            f"""
            lijst2 = {LIJST2}
            for rij in lijst2:
                for waarde in rij:
                    print(waarde, end=" ")
                print()
            print("Rijen :", len(lijst2))
            print("Kolommen :", len(lijst2[0]))
            """,
            "Een loop over de rijen, en daarin een loop over de waarden van die rij. Na elke rij een `print()` voor een nieuwe regel.",
            ptests=[([], "12 40 8 20 7\n10 4 3 20 40\nRijen : 2\nKolommen : 5")],
            start=f"lijst2 = {LIJST2}",
            boek="Labo 3, oefening 7",
        ),
        schrijf(
            """
            Schrijf drie functies voor een 2D-list `m`:
            - `bepaal_grootste(m)` geeft het grootste getal terug
            - `bepaal_frequentie(m, waarde)` geeft terug hoe vaak de waarde voorkomt
            - `toon_posities(m, waarde)` geeft een list van tuples `(rij, kolom)` terug met alle
              plaatsen waar de waarde staat

            Voor de matrix uit het labo: 40, 2 keer, op `[(0, 1), (1, 4)]`.
            """,
            """
            def bepaal_grootste(m):
                grootste = m[0][0]
                for rij in m:
                    for waarde in rij:
                        if waarde > grootste:
                            grootste = waarde
                return grootste

            def bepaal_frequentie(m, waarde):
                aantal = 0
                for rij in m:
                    for x in rij:
                        if x == waarde:
                            aantal += 1
                return aantal

            def toon_posities(m, waarde):
                posities = []
                for r in range(len(m)):
                    for k in range(len(m[r])):
                        if m[r][k] == waarde:
                            posities.append((r, k))
                return posities
            """,
            """
            Begin het grootste bij `m[0][0]`, niet bij 0 (denk aan negatieve getallen). Voor de
            posities heb je de **indexen** nodig, dus loop met `range(len(...))`.
            """,
            tests=[(f"bepaal_grootste({LIJST2})", 40), (f"bepaal_frequentie({LIJST2}, 40)", 2),
                   (f"toon_posities({LIJST2}, 40)", [(0, 1), (1, 4)]),
                   ("bepaal_grootste([[-5, -2], [-9, -2]])", -2),
                   ("toon_posities([[-5, -2], [-9, -2]], -2)", [(0, 1), (1, 1)])],
            start="def bepaal_grootste(m):",
            boek="Labo 3, oefening 7",
            uitdaging=True,
        ),
        schrijf(
            f"""
            Gebruik de drie functies van de vorige oefening (schrijf ze opnieuw) en toon voor
            `lijst2 = {LIJST2}` precies:
            - `De grootste waarde is 40 en komt 2 keer voor in de lijst op posities :`
            - `rij : 0 en kolom : 1`
            - `rij : 1 en kolom : 4`
            """,
            f"""
            def bepaal_grootste(m):
                grootste = m[0][0]
                for rij in m:
                    for waarde in rij:
                        if waarde > grootste:
                            grootste = waarde
                return grootste

            def bepaal_frequentie(m, waarde):
                aantal = 0
                for rij in m:
                    for x in rij:
                        if x == waarde:
                            aantal += 1
                return aantal

            def toon_posities(m, waarde):
                posities = []
                for r in range(len(m)):
                    for k in range(len(m[r])):
                        if m[r][k] == waarde:
                            posities.append((r, k))
                return posities

            lijst2 = {LIJST2}
            g = bepaal_grootste(lijst2)
            print("De grootste waarde is", g, "en komt", bepaal_frequentie(lijst2, g), "keer voor in de lijst op posities :")
            for r, k in toon_posities(lijst2, g):
                print("rij :", r, "en kolom :", k)
            """,
            "Het hoofdprogramma roept de functies aan en pakt elke tuple `(r, k)` uit in de for loop.",
            ptests=[([], "De grootste waarde is 40 en komt 2 keer voor in de lijst op posities :\nrij : 0 en kolom : 1\nrij : 1 en kolom : 4")],
            boek="Labo 3, oefening 7",
            uitdaging=True,
        ),
    ],
}
