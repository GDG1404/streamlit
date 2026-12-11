from helpers import les, voorspel, keuze, fout, aanvullen, schrijf, kort

LAB_M = "[[3, 4, 6, 8, 9], [6, 6, 6, 3, 4], [3, 7, 9, 0, 2]]"
LAB_R = "[[3, 9, 0, 5, 2], [3, 7, 8, 0, 8], [2, 8, 3, 8, 5]]"

NIVEAU = {
    "key": "numpy",
    "titel": "NumPy en matrices",
    "kort": "arrays, rijen, kolommen, transponeren",
    "hoofdstuk": "hoorcollege 7 · labo 5",
    "spiek": ["indexing", "for", "def"],
    "doel": "Je kan een NumPy-matrix maken, er elementen, rijen en kolommen uit halen en aanpassen, en een matrix doorlopen om ze te transponeren, spiegelen of roteren.",
    "uitleg": [
        les(
            "Lists of NumPy-arrays?",
            """
            *Uit labo 5.* Een list kan elementen van verschillende types bevatten en
            groeit en krimpt. Voor rekenwerk met vectoren en matrices is dat niet
            handig: `[4, 5] * 3` herhaalt de list, en `[4, 5] + 3` geeft een fout.

            Een **NumPy-array** bevat elementen van **hetzelfde type** en rekent
            element per element, zoals je het in de wiskunde verwacht. Je importeert
            NumPy altijd zo: `import numpy as np`.
            """,
            """
            import numpy as np
            print([4, 5] * 3)
            a = np.array([4, 5])
            print(a * 3)
            print(a + 3)
            """,
        ),
        les(
            "Een matrix maken",
            """
            - `np.zeros((rijen, kolommen))` maakt een matrix vol nullen. Let op de
              **dubbele haakjes**: de vorm is één tuple.
            - `np.array([[1, 2, 3], [4, 5, 6]])` maakt een matrix uit een list van rijen.
            - `m.shape` geeft de vorm als tuple `(rijen, kolommen)`.

            `np.zeros` maakt **kommagetallen**: NumPy toont ze als `0.` en `1.`.
            """,
            """
            import numpy as np
            m = np.zeros((2, 3))
            print(m)
            print(m.shape)
            a = np.array([[1, 2, 3], [4, 5, 6]])
            print(a)
            """,
        ),
        les(
            "Elementen, rijen en kolommen",
            """
            - `a[r, k]` (of `a[r][k]`) is het element op rij r en kolom k. Tellen
              begint bij 0.
            - `a[r]` is rij r; `a[:, k]` is kolom k (de `:` betekent "alle rijen").
            - `a[0:2, 1:3]` is een stuk van de matrix: rijen 0 en 1, kolommen 1 en 2.
              Net als bij `range` zit het einde er niet in.

            Je kan ook een heel stuk tegelijk een waarde geven: `a[:, 2] = 0` maakt de
            hele derde kolom nul. Dat gebruik je straks bij beeldverwerking.
            """,
            """
            import numpy as np
            a = np.array([[1, 2, 3], [4, 5, 6]])
            print(a[1, 2], a[0][1])
            print(a[0])
            print(a[:, 1])
            a[:, 2] = 0
            print(a)
            """,
        ),
        les(
            "Een matrix doorlopen",
            """
            Wil je met **elk** element iets doen, dan loop je met twee geneste loops
            over de indexen. Het aantal rijen en kolommen haal je uit `shape`.

            Zo toon je een matrix netjes, rij per rij (de functie `toon_matrix` uit
            labo 5):
            """,
            """
            import numpy as np

            def toon_matrix(m):
                rijen, kolommen = m.shape
                for r in range(rijen):
                    for k in range(kolommen):
                        print(m[r, k], end=" ")
                    print()

            toon_matrix(np.array([[3, 4, 6], [6, 6, 6]]))
            """,
        ),
        les(
            "Transponeren, spiegelen en roteren",
            """
            *Uit labo 5.* Drie bewerkingen, telkens met een **nieuwe** matrix:
            - **Transponeren**: rijen worden kolommen. Een matrix van r × k wordt
              k × r, en `nieuw[j, i] = m[i, j]`. NumPy kan het ook met `m.T`, maar in
              het labo moet je het zelf doen.
            - **Horizontaal spiegelen**: elke rij omgekeerd.
              `nieuw[i, j] = m[i, kolommen - 1 - j]`.
            - **Roteren** (een kwartdraai met de klok mee, zoals in labo 5): de vorm
              wordt k × r, en `nieuw[i, j] = m[rijen - 1 - j, i]`.

            Op papier: teken een kleine matrix van 2 × 3 en reken voor elk element na
            waar het naartoe gaat.
            """,
            """
            import numpy as np

            def transponeer_matrix(m):
                rijen, kolommen = m.shape
                nieuw = np.zeros((kolommen, rijen), dtype=int)
                for i in range(rijen):
                    for j in range(kolommen):
                        nieuw[j, i] = m[i, j]
                return nieuw

            m = np.array([[1, 2, 3], [4, 5, 6]])
            print(transponeer_matrix(m))
            print(m.T)
            """,
        ),
        les(
            "Toevalsgetallen in een matrix",
            """
            *Uit labo 5.* Met `randint(a, b)` uit de module `random` krijg je een
            toevalsgetal van a tot **en met** b. Vul je een matrix in twee geneste
            loops, dan krijg je een toevalsmatrix. Met `seed(...)` krijg je telkens
            dezelfde getallen: handig om te testen.
            """,
            """
            import numpy as np
            from random import randint, seed

            def genereer_matrix(rijen, kolommen):
                m = np.zeros((rijen, kolommen), dtype=int)
                for r in range(rijen):
                    for k in range(kolommen):
                        m[r, k] = randint(0, 9)
                return m

            seed(1)
            print(genereer_matrix(2, 4).shape)
            """,
        ),
    ],
    "oefeningen": [
        voorspel(
            """
            import numpy as np
            print([4, 5] * 3)
            print(np.array([4, 5]) * 3)
            """,
            "Een list maal 3 herhaalt de list. Een NumPy-array maal 3 vermenigvuldigt elk element: `[12 15]` (zonder komma's).",
            boek="Labo 5, inleiding",
        ),
        keuze(
            "Wat gebeurt er bij `[4, 5] + 3`?",
            ["Het geeft [7, 8]", "Het geeft [4, 5, 3]", "Een fout (TypeError): je kan geen getal bij een list optellen",
             "Het geeft 12"],
            2,
            "Bij een list werkt `+` alleen met een andere list. Met `np.array([4, 5]) + 3` krijg je wel `[7 8]`.",
            boek="Labo 5, inleiding",
        ),
        keuze(
            "Hoeveel **rijen** en **kolommen** heeft `np.zeros((3, 5))`?",
            ["3 rijen en 5 kolommen", "5 rijen en 3 kolommen", "15 rijen en 1 kolom", "3 rijen en 3 kolommen"],
            0,
            "De vorm is altijd (rijen, kolommen). Daarom maakt het examenskelet `np.zeros((hoogte, breedte))`: eerst de hoogte!",
        ),
        kort("Hoeveel elementen heeft `np.zeros((600, 900))`?", [600 * 900],
             "600 × 900 = 540 000. Zo groot is elk van de drie kleurmatrices op het examen."),
        voorspel(
            """
            import numpy as np
            a = np.array([[1, 2, 3], [4, 5, 6]])
            print(a.shape)
            print(a[1, 0], a[0][2])
            print(a[:, 1])
            """,
            "Vorm (2, 3). `a[1, 0]` is rij 1, kolom 0: 4. `a[0][2]` is 3. `a[:, 1]` is de tweede kolom: 2 en 5.",
        ),
        voorspel(
            """
            import numpy as np
            m = np.zeros((2, 4))
            m[0, :] = 1
            m[:, 3] = 5
            print(m)
            """,
            "Eerst wordt de hele eerste rij 1. Daarna de hele laatste kolom 5, ook in de eerste rij. `np.zeros` geeft kommagetallen, vandaar `1.` en `5.`.",
        ),
        voorspel(
            """
            import numpy as np
            m = np.array([[1, 2], [3, 4], [5, 6]])
            print(m.T)
            print(m.T.shape)
            """,
            "Transponeren: rij 0 wordt kolom 0. De vorm (3, 2) wordt (2, 3).",
        ),
        kort("Na `m = np.zeros((4, 6))` en `m[1:3, 2:5] = 7`: hoeveel elementen zijn 7?", [2 * 3],
             "Rijen 1 en 2 (2 rijen) en kolommen 2, 3 en 4 (3 kolommen): 2 × 3 = 6.",
             code="""
             import numpy as np
             m = np.zeros((4, 6))
             m[1:3, 2:5] = 7
             print(m)
             """),
        schrijf(
            """
            Schrijf een functie `toon_matrix(m)` die een NumPy-matrix rij per rij toont, met een spatie
            tussen de getallen (zoals in labo 5). Voor `np.array([[3, 4, 6], [6, 6, 6]])` verschijnt
            `3 4 6` en daaronder `6 6 6`.
            """,
            """
            import numpy as np

            def toon_matrix(m):
                rijen, kolommen = m.shape
                for r in range(rijen):
                    for k in range(kolommen):
                        print(m[r, k], end=" ")
                    print()

            toon_matrix(np.array([[3, 4, 6], [6, 6, 6]]))
            """,
            "Twee geneste loops met `end=\" \"`, en na elke rij een `print()` om naar de volgende regel te gaan.",
            ptests=[([], "3 4 6\n6 6 6")],
            start="import numpy as np\n\ndef toon_matrix(m):",
            boek="Labo 5, oefening 5",
        ),
        schrijf(
            """
            Schrijf een functie `transponeer_matrix(m)` die een **nieuwe** getransponeerde matrix teruggeeft,
            **zonder** `.T` of `transpose`. Van `[[1, 2, 3], [4, 5, 6]]` wordt het `[[1, 4], [2, 5], [3, 6]]`.
            """,
            """
            import numpy as np

            def transponeer_matrix(m):
                rijen, kolommen = m.shape
                nieuw = np.zeros((kolommen, rijen), dtype=int)
                for i in range(rijen):
                    for j in range(kolommen):
                        nieuw[j, i] = m[i, j]
                return nieuw
            """,
            "Maak eerst een lege matrix met de omgekeerde vorm (kolommen, rijen), en zet dan elk element `m[i, j]` op plaats `[j, i]`.",
            tests=[("transponeer_matrix(np.array([[1, 2, 3], [4, 5, 6]]))", [[1, 4], [2, 5], [3, 6]]),
                   (f"transponeer_matrix(np.array({LAB_M}))", [[3, 6, 3], [4, 6, 7], [6, 6, 9], [8, 3, 0], [9, 4, 2]]),
                   ("transponeer_matrix(np.array([[7]]))", [[7]])],
            start="import numpy as np\n\ndef transponeer_matrix(m):",
            verboden=[".T", "transpose"],
            boek="Labo 5, oefening 6",
        ),
        schrijf(
            """
            Schrijf een functie `spiegel_matrix_horizontaal(m)` die een nieuwe matrix teruggeeft waarin
            elke rij omgekeerd is. Gebruik loops, **geen** `fliplr` of `[::-1]`.
            Voor de matrix uit labo 5 wordt de eerste rij `3 4 6 8 9` dus `9 8 6 4 3`.
            """,
            """
            import numpy as np

            def spiegel_matrix_horizontaal(m):
                rijen, kolommen = m.shape
                nieuw = np.zeros((rijen, kolommen), dtype=int)
                for i in range(rijen):
                    for j in range(kolommen):
                        nieuw[i, j] = m[i, kolommen - 1 - j]
                return nieuw
            """,
            "Het element op kolom j komt van kolom `kolommen - 1 - j`. Reken het na voor j = 0 en voor de laatste kolom.",
            tests=[(f"spiegel_matrix_horizontaal(np.array({LAB_M}))", [[9, 8, 6, 4, 3], [4, 3, 6, 6, 6], [2, 0, 9, 7, 3]]),
                   ("spiegel_matrix_horizontaal(np.array([[1, 2]]))", [[2, 1]])],
            start="import numpy as np\n\ndef spiegel_matrix_horizontaal(m):",
            verboden=["fliplr", "flip(", "::-1"],
            boek="Labo 5, oefening 7",
        ),
        schrijf(
            """
            Schrijf een functie `roteer_matrix(m)` die de matrix een kwartdraai **met de klok mee** geeft
            (zoals in labo 5): een matrix van 3 × 5 wordt 5 × 3. Voor de matrix van labo 5 met eerste rij
            `3 9 0 5 2` wordt de eerste rij van het resultaat `2 3 3` (de eerste kolom, van onder naar boven).
            """,
            """
            import numpy as np

            def roteer_matrix(m):
                rijen, kolommen = m.shape
                nieuw = np.zeros((kolommen, rijen), dtype=int)
                for i in range(kolommen):
                    for j in range(rijen):
                        nieuw[i, j] = m[rijen - 1 - j, i]
                return nieuw
            """,
            """
            Rij i van het resultaat is kolom i van de oorspronkelijke matrix, **van onder naar boven** gelezen.
            Daarom `m[rijen - 1 - j, i]`. Teken het op papier voor een 2 × 3-matrix.
            """,
            tests=[(f"roteer_matrix(np.array({LAB_R}))", [[2, 3, 3], [8, 7, 9], [3, 8, 0], [8, 0, 5], [5, 8, 2]]),
                   ("roteer_matrix(np.array([[1, 2], [3, 4]]))", [[3, 1], [4, 2]])],
            start="import numpy as np\n\ndef roteer_matrix(m):",
            verboden=["rot90"],
            boek="Labo 5, oefening 8",
            uitdaging=True,
        ),
        schrijf(
            """
            Schrijf een functie `genereer_matrix(rijen, kolommen)` die een NumPy-matrix teruggeeft met
            toevalsgetallen van 0 tot en met 9. Gebruik `randint` uit de module `random`.
            """,
            """
            import numpy as np
            from random import randint

            def genereer_matrix(rijen, kolommen):
                m = np.zeros((rijen, kolommen), dtype=int)
                for r in range(rijen):
                    for k in range(kolommen):
                        m[r, k] = randint(0, 9)
                return m
            """,
            "Een lege matrix van de juiste vorm, en in twee geneste loops elk element een toevalsgetal geven.",
            tests=[("genereer_matrix(3, 4).shape", (3, 4)), ("genereer_matrix(5, 5).max() <= 9", True),
                   ("genereer_matrix(5, 5).min() >= 0", True)],
            start="import numpy as np\nfrom random import randint\n\ndef genereer_matrix(rijen, kolommen):",
            boek="Labo 5, oefening 5",
        ),
        schrijf(
            """
            Schrijf drie functies (labo 5, oefening 1):
            - `inlezen_lijst()` vraagt getallen tot de gebruiker enkel Enter geeft, en geeft de list terug
            - `bepaal_gemiddelde(lijst)` geeft het gemiddelde terug
            - `toon_lijst(lijst)` toont de getallen op één regel, met een spatie ertussen

            Het hoofdprogramma leest een list in, toont ze, en toont `Gemiddelde: ...`.
            Bij 4, 8 en 6 verschijnt `4 8 6` en `Gemiddelde: 6.0`.
            """,
            """
            def inlezen_lijst():
                lijst = []
                while True:
                    tekst = input("Getal: ")
                    if tekst == "":
                        break
                    lijst.append(int(tekst))
                return lijst

            def bepaal_gemiddelde(lijst):
                return sum(lijst) / len(lijst)

            def toon_lijst(lijst):
                for x in lijst:
                    print(x, end=" ")
                print()

            getallen = inlezen_lijst()
            toon_lijst(getallen)
            print("Gemiddelde:", bepaal_gemiddelde(getallen))
            """,
            "De loop-and-a-half van labo 2, maar nu bewaar je de getallen in een list.",
            ptests=[(["4", "8", "6", ""], "4 8 6\nGemiddelde: 6.0"), (["5", ""], "5\nGemiddelde: 5.0")],
            boek="Labo 5, oefening 1",
        ),
        schrijf(
            """
            Schrijf een functie `maak_x_lijst(ondergrens, bovengrens, opdeling)` die een list teruggeeft
            met `opdeling` punten op gelijke afstand, van de ondergrens tot (niet met) de bovengrens,
            afgerond op één cijfer na de komma. `maak_x_lijst(2, 6, 10)` geeft
            `[2.0, 2.4, 2.8, 3.2, 3.6, 4.0, 4.4, 4.8, 5.2, 5.6]`.
            """,
            """
            def maak_x_lijst(ondergrens, bovengrens, opdeling):
                afstand = (bovengrens - ondergrens) / opdeling
                lijst = []
                for i in range(opdeling):
                    lijst.append(round(ondergrens + i * afstand, 1))
                return lijst
            """,
            """
            De afstand is (bovengrens − ondergrens) / opdeling. Punt i ligt op ondergrens + i × afstand.
            Bereken het telkens vanaf de ondergrens; steeds de afstand bij het vorige punt optellen geeft
            kleine afrondingsfouten.
            """,
            tests=[("maak_x_lijst(2, 6, 10)", [2.0, 2.4, 2.8, 3.2, 3.6, 4.0, 4.4, 4.8, 5.2, 5.6]),
                   ("maak_x_lijst(0, 1, 4)", [0.0, 0.2, 0.5, 0.8])],
            start="def maak_x_lijst(ondergrens, bovengrens, opdeling):",
            boek="Labo 5, oefening 2",
        ),
        schrijf(
            """
            Schrijf een functie `bereken_functiewaarde(x)` die √x − 1 teruggeeft, en een functie
            `y_lijst(x_lijst)` die voor elke x de functiewaarde berekent, afgerond op één cijfer na de
            komma. Voor de x-waarden van de vorige oefening geeft dat
            `[0.4, 0.5, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4]`.
            """,
            """
            from math import sqrt

            def bereken_functiewaarde(x):
                return sqrt(x) - 1

            def y_lijst(x_lijst):
                ys = []
                for x in x_lijst:
                    ys.append(round(bereken_functiewaarde(x), 1))
                return ys
            """,
            "Loop over de x-waarden en roep voor elke x de functie aan.",
            tests=[("y_lijst([2.0, 2.4, 2.8, 3.2, 3.6, 4.0, 4.4, 4.8, 5.2, 5.6])", [0.4, 0.5, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4]),
                   ("round(bereken_functiewaarde(9), 1)", 2.0)],
            start="from math import sqrt\n\ndef bereken_functiewaarde(x):",
            boek="Labo 5, oefening 3",
        ),
        keuze(
            "In labo 5 teken je een sinus met matplotlib. Wat doen de laatste twee regels?",
            [
                "Ze berekenen de sinus van elke x",
                "plt.plot(x, y) tekent de punten (x, y) verbonden door lijnen, plt.show() toont de grafiek",
                "Ze slaan de grafiek op als afbeelding",
                "Ze maken de lists x en y aan",
            ],
            1,
            "De lists met x- en y-waarden maak je zelf, zoals in oefening 2 en 3. `plt.plot` tekent ze, `plt.show` toont het venster.",
            code="""
            import matplotlib.pyplot as plt
            import math
            x = [-4 * math.pi + i * 8 * math.pi / 100 for i in range(100)]
            y = [math.sin(a) for a in x]
            plt.plot(x, y)
            plt.show()
            """,
            draai=False,
            boek="Labo 5, oefening 4",
        ),
    ],
}
