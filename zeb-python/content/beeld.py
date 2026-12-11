from helpers import les, voorspel, keuze, fout, aanvullen, schrijf, kort, skelet, keuze_beeld

LAB = "Labo 6, oefening "

NIVEAU = {
    "key": "beeld",
    "titel": "Beeldverwerking",
    "kort": "het examenskelet, kleuren, vlaggen",
    "hoofdstuk": "hoorcollege 9 · labo 6 · examen",
    "spiek": ["indexing", "for", "imports"],
    "doel": "Je kan in het skelet van het examen een afbeelding maken met drie kleurmatrices: kleurvlakken met slices, cirkels en lijnen met twee geneste loops, en een assenkruis met invoer van de gebruiker.",
    "uitleg": [
        les(
            "Het skelet dat je op het examen krijgt",
            """
            *Uit labo 6.* Op het examen krijg je dit programma. Jij schrijft alleen het stuk
            bij `# jouw code`.
            - `breedte` en `hoogte`: de grootte van de afbeelding in pixels.
            - `r_out`, `g_out` en `b_out`: drie matrices, één per kleur (rood, groen en
              blauw), met `hoogte` **rijen** en `breedte` **kolommen**. Ze zijn vol nullen,
              dus de afbeelding is **zwart**.
            - Op het einde wordt elke matrix een afbeelding met gehele getallen van 0 tot
              255 (`np.uint8`). `Image.merge` voegt de drie kleuren samen en `show()` toont
              het resultaat.

            **In de app** is de afbeelding **180 × 120** in plaats van 900 × 600 (vijf keer
            kleiner), zodat de computer je code snel kan controleren. Gebruik in je code
            altijd `breedte` en `hoogte` in plaats van vaste getallen, dan werkt ze voor
            beide groottes.

            Klik op *skelet tonen* in de code om alle regels te zien.
            """,
            skelet(),
        ),
        les(
            "Kleuren: rood, groen en blauw",
            """
            Elke pixel heeft drie waarden van 0 tot 255: hoeveel **rood**, **groen** en
            **blauw** licht. Licht mengen werkt anders dan verf mengen:
            - zwart (0, 0, 0) en wit (255, 255, 255)
            - rood (255, 0, 0), groen (0, 255, 0), blauw (0, 0, 255)
            - **geel** (255, 255, 0) = rood + groen
            - **cyaan** (0, 255, 255) = groen + blauw
            - **magenta** (255, 0, 255) = rood + blauw
            - grijs: drie gelijke waarden, zoals (128, 128, 128)
            - oranje (255, 165, 0)

            `r_out[:, :] = 255` zet **alle** pixels van de rode matrix op 255. Een kleur
            die 0 moet zijn, hoef je niet in te vullen: alles begint op 0.
            """,
            skelet("""
            r_out[:, :] = 255
            g_out[:, :] = 165
            """),
        ),
        les(
            "Rechthoeken kleuren met slices",
            """
            `r_out[rij_van:rij_tot, kol_van:kol_tot] = 255` kleurt een rechthoek rood.
            - **Eerst de rij** (hoe ver van boven), **dan de kolom** (hoe ver van links).
            - Rij 0 is **bovenaan**, kolom 0 is **links**. De rijen tellen naar beneden!
            - Zoals bij `range` zit het einde er niet in.
            - `:` alleen betekent "alles": `r_out[:, 0:60]` zijn alle rijen, kolommen 0 tot 59.

            Wil je een kleur met meer dan één kanaal, zoals geel, dan vul je dezelfde
            rechthoek in **twee** (of drie) matrices in.
            """,
            skelet("""
            # een gele rechthoek in het midden
            r_out[hoogte // 4:3 * hoogte // 4, breedte // 4:3 * breedte // 4] = 255
            g_out[hoogte // 4:3 * hoogte // 4, breedte // 4:3 * breedte // 4] = 255
            """),
            papier="""
            Teken op ruitjespapier een kleine "afbeelding" van 9 breed en 6 hoog, en kleur
            de vakjes die je code verandert. Zo zie je meteen of je rijen en kolommen
            juist gebruikt.
            """,
        ),
        les(
            "Vlaggen met banden",
            """
            Een vlag met drie **verticale** banden (België, Frankrijk, Italië): elke band is
            `breedte // 3` breed en loopt over **alle rijen**: `[:, van:tot]`.

            Drie **horizontale** banden (Nederland, Duitsland): elke band is `hoogte // 3`
            hoog en loopt over **alle kolommen**: `[van:tot, :]`.

            De Belgische vlag: zwart, geel (255, 255, 0) en rood. Zwart hoef je niet te
            kleuren.
            """,
            skelet("""
            derde = breedte // 3
            # geel in het midden
            r_out[:, derde:2 * derde] = 255
            g_out[:, derde:2 * derde] = 255
            # rood rechts
            r_out[:, 2 * derde:] = 255
            """),
        ),
        les(
            "Een functie voor een rechthoek",
            """
            Moet je veel rechthoeken kleuren, schrijf dan één keer een functie die de drie
            matrices tegelijk invult. Zo schrijf je minder op papier en maak je minder fouten.

            De functie verandert de matrices met `[...] = ...`. Dat mag zonder `global`,
            want je maakt geen **nieuwe** variabele `r_out`: je verandert de inhoud van de
            bestaande.
            """,
            skelet("""
            def rechthoek(rij_van, rij_tot, kol_van, kol_tot, r, g, b):
                r_out[rij_van:rij_tot, kol_van:kol_tot] = r
                g_out[rij_van:rij_tot, kol_van:kol_tot] = g
                b_out[rij_van:rij_tot, kol_van:kol_tot] = b

            derde = hoogte // 3
            rechthoek(0, derde, 0, breedte, 255, 0, 0)
            rechthoek(derde, 2 * derde, 0, breedte, 255, 255, 255)
            rechthoek(2 * derde, hoogte, 0, breedte, 0, 0, 255)
            """),
        ),
        les(
            "Pixel per pixel: een cirkel",
            """
            Een cirkel is geen rechthoek, dus slices helpen niet. Je loopt met **twee
            geneste loops** over alle pixels: `y` is de rij, `x` de kolom. Een pixel ligt
            in de cirkel als zijn afstand tot het middelpunt (mx, my) niet groter is dan de
            straal (Pythagoras):

            `(x - mx) ** 2 + (y - my) ** 2 <= straal ** 2`

            Let op de volgorde: `r_out[y, x]`, eerst de rij!
            """,
            skelet("""
            mx = breedte // 2
            my = hoogte // 2
            straal = 40
            for y in range(hoogte):
                for x in range(breedte):
                    if (x - mx) ** 2 + (y - my) ** 2 <= straal ** 2:
                        r_out[y, x] = 255
                        g_out[y, x] = 255
                        b_out[y, x] = 255
            """),
        ),
        les(
            "Een dikke lijn",
            """
            Een horizontale lijn van 5 pixels dik rond rij `rij`: de lijn zelf, plus 2 rijen
            erboven en 2 eronder. Met een slice: `[rij - 2:rij + 3, :]` (het einde zit er
            niet in, dus + 3).

            Op het examen is een as **25 pixels** dik: 12 erboven, de rij zelf en 12
            eronder, dus `[rij - 12:rij + 13, :]`. Kijk na: 13 − (−12) = 25.
            """,
            skelet("""
            rij = 60
            half = 2
            r_out[rij - half:rij + half + 1, :] = 255
            g_out[rij - half:rij + half + 1, :] = 255
            b_out[rij - half:rij + half + 1, :] = 255
            """),
        ),
        les(
            "Schuine lijnen: y = m · x",
            """
            *Uit labo 6, oefening 6.* Een rechte door de oorsprong (linksboven) is
            `y = m * x`, met de richtingscoëfficiënt `m = Δy / Δx`. Voor de diagonaal van
            linksboven naar rechtsonder is `m = hoogte / breedte`: als x = breedte, dan is
            y = hoogte.

            Een pixel ligt op een lijn van dikte `dikte` als `abs(y - m * x) < dikte / 2`.
            In de app is de dikte 2, op het examen 10.

            De andere diagonaal (van linksonder naar rechtsboven) is
            `y = hoogte - m * x`.

            *In de opgave staat "de verhouding breedte/hoogte". Met y als rij en x als
            kolom is de rico hoogte / breedte; kijk het na met een punt op de diagonaal.*
            """,
            skelet("""
            m = hoogte / breedte
            dikte = 2
            for y in range(hoogte):
                for x in range(breedte):
                    if abs(y - m * x) < dikte / 2:
                        r_out[y, x] = 255
                        g_out[y, x] = 255
                        b_out[y, x] = 255
            """),
        ),
        les(
            "Een kleurverloop",
            """
            Een kleur die **geleidelijk** verandert: in kolom `x` krijgt rood de waarde
            `x * 255 // (breedte - 1)`. Kolom 0 krijgt 0 (zwart), de laatste kolom 255
            (helrood). Hier gaat blauw in de andere richting.
            """,
            skelet("""
            for x in range(breedte):
                r_out[:, x] = x * 255 // (breedte - 1)
                b_out[:, x] = 255 - x * 255 // (breedte - 1)
            """),
        ),
        les(
            "Checklist voor het examen",
            """
            - Schrijf `breedte` en `hoogte`, geen vaste getallen.
            - Eerst de **rij** (y), dan de **kolom** (x): `r_out[y, x]` en `r_out[rijen, kolommen]`.
            - Rij 0 is **bovenaan**.
            - Een kleur = drie matrices. Wit is 255 in **alle drie**.
            - Teken je iets **over** een andere kleur, zet dan ook de kanalen die 0 moeten
              worden terug op 0. Wat je laatst tekent, ligt bovenaan.
            - Een band van dikte 25 rond rij `r`: `[r - 12:r + 13]`.
            - Een cirkel of schuine lijn: twee geneste loops en een voorwaarde met `if`.
            - Vraagt de opgave invoer, gebruik dan `int(input(...))`.
            """,
        ),
    ],
    "oefeningen": [
        keuze(
            "Op het examen is `breedte = 900` en `hoogte = 600`. Hoeveel **rijen** heeft `r_out`?",
            ["900", "600", "3", "540 000"],
            1,
            "`np.zeros((hoogte, breedte))`: eerst het aantal rijen (600), dan het aantal kolommen (900).",
        ),
        keuze(
            "Welke kleur heeft een pixel met r = 255, g = 255 en b = 0?",
            ["Wit", "Geel", "Cyaan", "Oranje"],
            1,
            "Rood licht + groen licht = geel. Voor wit moet ook blauw 255 zijn.",
        ),
        kort("Welke waarden krijgen r, g en b voor **cyaan**? Schrijf als `r,g,b`.", ["0,255,255", "(0,255,255)"],
             "Cyaan = groen + blauw: (0, 255, 255)."),
        kort("Welke waarden krijgen r, g en b voor **magenta**? Schrijf als `r,g,b`.", ["255,0,255", "(255,0,255)"],
             "Magenta = rood + blauw: (255, 0, 255)."),
        keuze(
            "Welke pixel verandert `r_out[10, 50] = 255`?",
            [
                "De pixel 10 pixels van boven en 50 pixels van links",
                "De pixel 10 pixels van links en 50 pixels van boven",
                "De pixel 10 pixels van onder en 50 pixels van links",
                "Alle pixels van rij 10 tot rij 50",
            ],
            0,
            "Eerst de rij (van boven geteld), dan de kolom (van links geteld).",
        ),
        voorspel(
            """
            import numpy as np
            breedte = 9
            hoogte = 6
            r_out = np.zeros((hoogte, breedte), dtype=int)
            r_out[:, breedte // 3:2 * breedte // 3] = 1
            r_out[0, :] = 2
            print(r_out)
            """,
            "Kolommen 3, 4 en 5 worden 1 (een verticale band), daarna wordt de hele bovenste rij 2. Zo ziet een kleine vlag eruit als matrix.",
        ),
        voorspel(
            """
            import numpy as np
            breedte = 900
            hoogte = 600
            r_out = np.zeros((hoogte, breedte))
            print(r_out.shape)
            print(len(r_out), len(r_out[0]))
            print(r_out[599, 899])
            """,
            "De vorm is (rijen, kolommen) = (600, 900). `len(r_out)` telt de rijen, `len(r_out[0])` de kolommen van rij 0. De laatste pixel is `[599, 899]` en is 0.0 (zwart).",
        ),
        keuze_beeld(
            "Welke afbeelding maakt deze code?",
            "r_out[:, :breedte // 2] = 255",
            [
                "r_out[:hoogte // 2, :] = 255",
                "r_out[:, :breedte // 2] = 255",
                "r_out[:, breedte // 2:] = 255",
                "r_out[hoogte // 2:, :] = 255",
            ],
            1,
            "`[:, :breedte // 2]`: alle rijen, de kolommen van 0 tot de helft. Dat is de **linkerhelft**.",
        ),
        keuze_beeld(
            "Welke afbeelding maakt deze code?",
            "g_out[:hoogte // 3, :] = 255",
            [
                "g_out[:hoogte // 3, :] = 255",
                "g_out[:, :breedte // 3] = 255",
                "g_out[2 * hoogte // 3:, :] = 255",
                "g_out[hoogte // 3:2 * hoogte // 3, :] = 255",
            ],
            0,
            "Het eerste deel van de index gaat over de **rijen**: `:hoogte // 3` is het bovenste derde, over alle kolommen.",
        ),
        keuze_beeld(
            "Welke vlag maakt deze code?",
            """
            derde = hoogte // 3
            r_out[derde:2 * derde, :] = 255
            r_out[2 * derde:, :] = 255
            g_out[2 * derde:, :] = 204
            """,
            [
                """
                derde = breedte // 3
                r_out[:, derde:2 * derde] = 255
                g_out[:, derde:2 * derde] = 255
                r_out[:, 2 * derde:] = 255
                """,
                """
                derde = hoogte // 3
                r_out[:derde, :] = 255
                g_out[:derde, :] = 204
                r_out[derde:2 * derde, :] = 255
                """,
                """
                derde = hoogte // 3
                r_out[derde:2 * derde, :] = 255
                r_out[2 * derde:, :] = 255
                g_out[2 * derde:, :] = 204
                """,
                """
                derde = breedte // 3
                r_out[:, derde:2 * derde] = 255
                r_out[:, 2 * derde:] = 255
                g_out[:, 2 * derde:] = 204
                """,
            ],
            2,
            "Horizontale banden (de rijen veranderen): boven zwart, midden rood (255, 0, 0), onder goud (255, 204, 0). Dat is de Duitse vlag.",
        ),
        keuze_beeld(
            "Welke afbeelding maakt deze code?",
            """
            for y in range(hoogte):
                for x in range(breedte):
                    if (x - breedte // 4) ** 2 + (y - hoogte // 2) ** 2 <= 30 ** 2:
                        b_out[y, x] = 255
            """,
            [
                """
                for y in range(hoogte):
                    for x in range(breedte):
                        if (x - breedte // 2) ** 2 + (y - hoogte // 2) ** 2 <= 30 ** 2:
                            b_out[y, x] = 255
                """,
                """
                for y in range(hoogte):
                    for x in range(breedte):
                        if (x - 3 * breedte // 4) ** 2 + (y - hoogte // 2) ** 2 <= 30 ** 2:
                            b_out[y, x] = 255
                """,
                """
                for y in range(hoogte):
                    for x in range(breedte):
                        if (x - breedte // 4) ** 2 + (y - hoogte // 2) ** 2 <= 30 ** 2:
                            b_out[y, x] = 255
                """,
                """
                for y in range(hoogte):
                    for x in range(breedte):
                        if (x - breedte // 2) ** 2 + (y - hoogte // 4) ** 2 <= 30 ** 2:
                            b_out[y, x] = 255
                """,
            ],
            2,
            "Het middelpunt is (breedte // 4, hoogte // 2): een kwart van links, halfweg in de hoogte. Een blauwe cirkel links.",
        ),
        keuze_beeld(
            "Welke afbeelding maakt deze code?",
            """
            m = hoogte / breedte
            for y in range(hoogte):
                for x in range(breedte):
                    if abs(y - (hoogte - m * x)) < 1:
                        g_out[y, x] = 255
            """,
            [
                """
                m = hoogte / breedte
                for y in range(hoogte):
                    for x in range(breedte):
                        if abs(y - m * x) < 1:
                            g_out[y, x] = 255
                """,
                """
                m = hoogte / breedte
                for y in range(hoogte):
                    for x in range(breedte):
                        if abs(y - (hoogte - m * x)) < 1:
                            g_out[y, x] = 255
                """,
                """
                g_out[hoogte // 2 - 1:hoogte // 2 + 1, :] = 255
                """,
                """
                g_out[:, breedte // 2 - 1:breedte // 2 + 1] = 255
                """,
            ],
            1,
            "Voor x = 0 is y = hoogte (linksonder), voor x = breedte is y = 0 (rechtsboven). Een groene diagonaal van linksonder naar rechtsboven.",
        ),
        kort(
            "Op het examen is de afbeelding 900 breed. Welke **kolommen** vormen de middelste band van een verticale driekleur? Schrijf als `van:tot`.",
            ["300:600", "breedte//3:2*breedte//3"],
            "900 // 3 = 300. De middelste band: `r_out[:, 300:600]`, of beter `r_out[:, breedte // 3:2 * breedte // 3]`.",
        ),
        kort(
            "Een horizontale as van **25** pixels dik moet gecentreerd liggen rond rij 400. Welke slice van rijen gebruik je? Schrijf als `van:tot`.",
            ["388:413"],
            "12 rijen erboven, de rij zelf en 12 eronder: rijen 388 tot en met 412. Het einde zit er niet in, dus `388:413`.",
        ),
        kort(
            "Hoeveel pixels heeft een afbeelding van 900 × 600 in totaal?",
            [900 * 600],
            "900 × 600 = 540 000 pixels, en per pixel 3 waarden (r, g, b).",
        ),
        fout(
            "Deze code moet een horizontale lijn tekenen op rij 2, maar stopt met een fout. Op welke regel zit de fout?",
            """
            import numpy as np
            breedte = 9
            hoogte = 6
            r_out = np.zeros((hoogte, breedte), dtype=int)
            for x in range(breedte):
                for y in range(hoogte):
                    if y == 2:
                        r_out[x, y] = 1
            print(r_out)
            """,
            8,
            """
            import numpy as np
            breedte = 9
            hoogte = 6
            r_out = np.zeros((hoogte, breedte), dtype=int)
            for x in range(breedte):
                for y in range(hoogte):
                    if y == 2:
                        r_out[y, x] = 1
            print(r_out)
            """,
            "Eerst de **rij** (y), dan de kolom (x): `r_out[y, x]`. Met `r_out[x, y]` vraagt de code rij 6, maar er zijn maar 6 rijen (0 tot 5): IndexError.",
        ),
        aanvullen(
            "Vul aan zodat de **Nederlandse** vlag verschijnt: rood, wit en blauw in horizontale banden.",
            skelet("""
            derde = hoogte // 3
            # rood boven
            r_out[:derde, :] = 255
            # wit in het midden
            r_out[derde:2 * derde, :] = 255
            g_out[derde:2 * derde, :] = 255
            b_out[___:___, :] = 255
            # blauw onder
            b_out[___:, :] = 255
            """),
            [["derde"], ["2*derde", "derde*2"], ["2*derde", "derde*2"]],
            "Het witte midden is rij `derde` tot `2 * derde`, in alle drie de kleuren. Blauw loopt van `2 * derde` tot het einde.",
        ),
        aanvullen(
            "Vul de voorwaarde aan zodat er een witte, volle cirkel met straal 40 in het midden komt.",
            skelet("""
            mx = breedte // 2
            my = hoogte // 2
            straal = 40
            for y in range(hoogte):
                for x in range(breedte):
                    if (x - mx) ** 2 + (y - ___) ** 2 <= ___:
                        r_out[y, x] = 255
                        g_out[y, x] = 255
                        b_out[y, x] = 255
            """),
            [["my"], ["straal**2", "straal*straal", "1600", "40**2"]],
            "Het kwadraat van de afstand tot het middelpunt mag niet groter zijn dan `straal ** 2` (Pythagoras).",
        ),
        schrijf(
            "Maak de hele afbeelding **geel**.",
            skelet("""
            r_out[:, :] = 255
            g_out[:, :] = 255
            """),
            "Geel = rood + groen. Blauw blijft 0.",
            start=skelet(),
            beeldtests=[[]],
        ),
        schrijf(
            "Maak de **Belgische** vlag: drie verticale banden, zwart, geel (255, 255, 0) en rood (255, 0, 0).",
            skelet("""
            derde = breedte // 3
            r_out[:, derde:2 * derde] = 255
            g_out[:, derde:2 * derde] = 255
            r_out[:, 2 * derde:] = 255
            """),
            "Verticale banden: de kolommen veranderen, `[:, van:tot]`. Zwart hoef je niet te kleuren.",
            start=skelet(),
            beeldtests=[[]],
        ),
        schrijf(
            "Maak de **Franse** vlag: drie verticale banden, blauw (0, 0, 255), wit en rood (255, 0, 0).",
            skelet("""
            derde = breedte // 3
            b_out[:, :derde] = 255
            r_out[:, derde:2 * derde] = 255
            g_out[:, derde:2 * derde] = 255
            b_out[:, derde:2 * derde] = 255
            r_out[:, 2 * derde:] = 255
            """),
            "Wit heeft 255 in alle drie de kleuren. Je kan ook de functie `rechthoek` uit de uitleg gebruiken.",
            start=skelet(),
            beeldtests=[[]],
        ),
        schrijf(
            "Maak de **Duitse** vlag: drie horizontale banden, zwart, rood (255, 0, 0) en goud (255, 204, 0).",
            skelet("""
            derde = hoogte // 3
            r_out[derde:2 * derde, :] = 255
            r_out[2 * derde:, :] = 255
            g_out[2 * derde:, :] = 204
            """),
            "Horizontale banden: de rijen veranderen, `[van:tot, :]`.",
            start=skelet(),
            beeldtests=[[]],
        ),
        schrijf(
            """
            Maak de **Japanse** vlag: een witte achtergrond met een rode (255, 0, 0) volle cirkel in het
            midden (`breedte // 2`, `hoogte // 2`), met straal `hoogte * 3 // 10`.
            """,
            skelet("""
            r_out[:, :] = 255
            g_out[:, :] = 255
            b_out[:, :] = 255
            mx = breedte // 2
            my = hoogte // 2
            straal = hoogte * 3 // 10
            for y in range(hoogte):
                for x in range(breedte):
                    if (x - mx) ** 2 + (y - my) ** 2 <= straal ** 2:
                        g_out[y, x] = 0
                        b_out[y, x] = 0
            """),
            """
            Eerst alles wit. In de cirkel moet de pixel rood worden: rood blijft 255, groen en blauw gaan
            terug naar 0.
            """,
            start=skelet(),
            beeldtests=[[]],
        ),
        schrijf(
            """
            Maak een **Scandinavisch kruis** zoals de Zweedse vlag: een blauwe (0, 0, 255) achtergrond met
            een geel (255, 255, 0) kruis. De verticale balk is kolom 50 tot 70, de horizontale balk rij 50
            tot 70 (telkens het einde niet inbegrepen).
            """,
            skelet("""
            b_out[:, :] = 255
            # verticale balk
            r_out[:, 50:70] = 255
            g_out[:, 50:70] = 255
            b_out[:, 50:70] = 0
            # horizontale balk
            r_out[50:70, :] = 255
            g_out[50:70, :] = 255
            b_out[50:70, :] = 0
            """),
            "Geel over blauw: rood en groen worden 255, en blauw moet terug op 0, anders krijg je wit.",
            start=skelet(),
            beeldtests=[[]],
        ),
        schrijf(
            """
            Vraag de gebruiker de oorsprong van een assenstelsel: eerst `oor_ver` (de rij van de
            horizontale as), dan `oor_hor` (de kolom van de verticale as). Teken een **blauwe horizontale**
            as en een **rode verticale** as door de oorsprong. In de app is elke as **5** pixels dik (2 aan
            elke kant), op het examen 25. Waar de assen kruisen, ligt de **rode** as bovenaan.
            """,
            skelet("""
            oor_ver = int(input("Rij van de oorsprong: "))
            oor_hor = int(input("Kolom van de oorsprong: "))
            half = 2
            # blauwe horizontale as
            b_out[oor_ver - half:oor_ver + half + 1, :] = 255
            # rode verticale as, erover
            r_out[:, oor_hor - half:oor_hor + half + 1] = 255
            b_out[:, oor_hor - half:oor_hor + half + 1] = 0
            """),
            """
            De horizontale as loopt over **alle kolommen** rond rij `oor_ver`, de verticale over **alle
            rijen** rond kolom `oor_hor`. Omdat rood bovenaan moet liggen, teken je het als laatste en zet
            je daar blauw terug op 0. Op het examen: `half = 12`.
            """,
            start=skelet(),
            beeldtests=[["80", "140"], ["30", "45"]],
            boek=LAB + "4",
        ),
        schrijf(
            """
            Vervolg op de vorige oefening: vraag na `oor_ver` en `oor_hor` ook de **straal**. Teken de assen
            zoals hiervoor, en daarna een **witte, volle cirkel** met de oorsprong als middelpunt.
            """,
            skelet("""
            oor_ver = int(input("Rij van de oorsprong: "))
            oor_hor = int(input("Kolom van de oorsprong: "))
            straal = int(input("Straal: "))
            half = 2
            b_out[oor_ver - half:oor_ver + half + 1, :] = 255
            r_out[:, oor_hor - half:oor_hor + half + 1] = 255
            b_out[:, oor_hor - half:oor_hor + half + 1] = 0
            for y in range(hoogte):
                for x in range(breedte):
                    if (x - oor_hor) ** 2 + (y - oor_ver) ** 2 <= straal ** 2:
                        r_out[y, x] = 255
                        g_out[y, x] = 255
                        b_out[y, x] = 255
            """),
            """
            Het middelpunt is de oorsprong: kolom `oor_hor` (x) en rij `oor_ver` (y). Teken de cirkel als
            laatste, dan ligt hij bovenop de assen.
            """,
            start=skelet(),
            beeldtests=[["80", "140", "20"], ["60", "90", "35"]],
            boek=LAB + "5",
        ),
        schrijf(
            """
            Maak een zwarte afbeelding met **twee witte diagonalen**: van linksboven naar rechtsonder en van
            linksonder naar rechtsboven. Gebruik `m = hoogte / breedte` en `dikte = 2` (op het examen 10).
            Een pixel ligt op de eerste diagonaal als `abs(y - m * x) < dikte / 2`, en op de tweede als
            `abs(y - (hoogte - m * x)) < dikte / 2`.
            """,
            skelet("""
            m = hoogte / breedte
            dikte = 2
            for y in range(hoogte):
                for x in range(breedte):
                    if abs(y - m * x) < dikte / 2 or abs(y - (hoogte - m * x)) < dikte / 2:
                        r_out[y, x] = 255
                        g_out[y, x] = 255
                        b_out[y, x] = 255
            """),
            "Twee geneste loops over alle pixels, en één `if` met `or` voor de twee diagonalen.",
            start=skelet(),
            beeldtests=[[]],
            boek=LAB + "6",
        ),
        schrijf(
            """
            Maak een **kleurverloop** van zwart (links) naar helgroen (rechts): in kolom `x` is groen
            `x * 255 // (breedte - 1)`.
            """,
            skelet("""
            for x in range(breedte):
                g_out[:, x] = x * 255 // (breedte - 1)
            """),
            "Eén loop over de kolommen; `g_out[:, x]` is de hele kolom x.",
            start=skelet(),
            beeldtests=[[]],
        ),
        schrijf(
            """
            Maak een zwarte afbeelding met een **witte rand** van 5 pixels breed langs alle vier de kanten.
            """,
            skelet("""
            rand = 5
            for kanaal in (r_out, g_out, b_out):
                kanaal[:rand, :] = 255
                kanaal[hoogte - rand:, :] = 255
                kanaal[:, :rand] = 255
                kanaal[:, breedte - rand:] = 255
            """),
            """
            Vier rechthoeken: de bovenste en onderste rijen, en de linkse en rechtse kolommen. In de
            modeloplossing loopt een `for` over de drie matrices; vier regels per kleur mag ook.
            """,
            start=skelet(),
            beeldtests=[[]],
        ),
        schrijf(
            """
            Maak een **dambord** van zwarte en witte vakjes van 20 × 20 pixels. Het vakje linksboven is wit.
            Tip: een pixel ligt in een wit vakje als `(x // 20 + y // 20) % 2 == 0`.
            """,
            skelet("""
            for y in range(hoogte):
                for x in range(breedte):
                    if (x // 20 + y // 20) % 2 == 0:
                        r_out[y, x] = 255
                        g_out[y, x] = 255
                        b_out[y, x] = 255
            """),
            "`x // 20` is het nummer van de kolom van vakjes, `y // 20` dat van de rij. Is de som even, dan is het vakje wit.",
            start=skelet(),
            beeldtests=[[]],
            uitdaging=True,
        ),
    ],
}
