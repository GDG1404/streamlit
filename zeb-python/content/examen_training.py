from helpers import les, voorspel, keuze, kort, schrijf, skelet, keuze_beeld

B = "Proefexamen, deel B"
A1 = "Proefexamen, algoritme 1"
A2 = "Proefexamen, algoritme 2"

PRIJZEN = 'prijzen = {"brood": 2.5, "melk": 1.25, "kaas": 4.75, "appel": 0.5}'

NIVEAU = {
    "key": "examen",
    "titel": "Proefexamen: programmeren en algoritmes",
    "kort": "deel B en de twee algoritmes",
    "hoofdstuk": "examen · alle niveaus",
    "spiek": ["def", "list-ops", "dict-ops"],
    "doel": "Je kan code lezen en zeggen wat ze doet (deel B), en op papier een algoritme schrijven met lists, dictionaries en functies (algoritme 1) en met de matrices van een afbeelding (algoritme 2).",
    "uitleg": [
        les(
            "Zo ziet het examen eruit",
            """
            Volgens het leerstofoverzicht van de prof (20 punten):
            - **Opdracht in het labo** (2 punten): al gebeurd.
            - **Deel A, theorie** (4 punten): korte vragen. Een echt examen daarvan staat
              in *Oefenexamen: theorie (deel A)*.
            - **Deel B, programmeren** (4 punten): je krijgt code en zegt wat het resultaat
              is. Alle data- en programmastructuren, scope en levensduur van variabelen,
              kopiëren met `copy` en `deepcopy`.
            - **Algoritme 1** (5 punten): zelf een groter programma schrijven, zoals in de
              labo's.
            - **Algoritme 2** (5 punten): een variant van het labo beeldverwerking.

            *De vragen hieronder zijn zelfgemaakt in de stijl van het examen; het zijn
            geen echte examenvragen.* Maak ze **op papier**, met alleen de cheat sheet
            erbij, en kijk pas daarna na met de computer.
            """,
        ),
        les(
            "Deel B: code lezen zonder fouten",
            """
            - Maak een **variabelentabel**: een kolom per variabele, een nieuwe rij bij elke
              verandering.
            - Bij een **functie**: welke variabelen zijn **lokaal**? Een toekenning in een
              functie maakt een lokale variabele, behalve met `global`.
            - Bij **lists en dictionaries**: is het dezelfde list (alias, `b = a`) of een
              kopie? Een gewone kopie (`a.copy()`, `a[:]`) deelt de lists **in** de list nog;
              alleen `copy.deepcopy` kopieert alles.
            - Let op `range` (het einde zit er niet in), `//` en `%`, en hoe `print` een list
              (`[1, 2]`), een tuple (`(1, 2)`) en tekst in een list (`['a']`) toont.
            - `print(a, b)` zet een **spatie** tussen a en b.
            """,
        ),
        les(
            "Herhaling: alias, copy en deepcopy",
            """
            Drie manieren om "dezelfde" list te hebben. Volg ze stap voor stap: welke
            veranderen mee als je `a` verandert?
            """,
            """
            import copy
            a = [[1, 2], [3]]
            b = a
            c = a.copy()
            d = copy.deepcopy(a)
            a[0].append(9)
            a.append([4])
            print(b)
            print(c)
            print(d)
            """,
            boek="Examenstof: copy en deepcopy",
        ),
        les(
            "Herhaling: scope en levensduur",
            """
            Een lokale variabele bestaat alleen **tijdens** de aanroep van de functie. Bij
            de volgende aanroep begint ze opnieuw. Een globale variabele blijft bestaan.
            """,
            """
            teller = 0

            def verhoog():
                global teller
                teller += 1
                stap = 1
                stap += 1
                return stap

            print(verhoog(), verhoog(), teller)
            """,
            boek="Examenstof: scope en levensduur",
        ),
        les(
            "Algoritme 1: een programma schrijven op papier",
            """
            1. Lees de opgave **twee keer**. Onderstreep de invoer, de uitvoer en de tekst
               die letterlijk moet verschijnen.
            2. Schrijf een **klein voorbeeld** uit met de hand: deze invoer, deze uitvoer.
            3. Splits het probleem in **functies** (inlezen, berekenen, tonen). Vaak staan
               de namen al in de opgave.
            4. Schrijf de code. Weet je een stuk niet, schrijf dan de rest toch: er zijn
               deelpunten.
            5. **Test** je code met je voorbeeld, regel per regel, met een variabelentabel.
            6. Checklist: dubbele punten, inspringen, `int(input(...))`, `return` in plaats
               van `print` waar iets teruggegeven moet worden.
            """,
        ),
        les(
            "Algoritme 2: beeldverwerking op het examen",
            """
            1. Teken de afbeelding op papier met de **coördinaten** erbij: rij 0 boven,
               kolom 0 links, en de punten die de opgave noemt.
            2. Schrijf per vlak op welke **kleur** het krijgt, als (r, g, b).
            3. Een **rechthoek** of band: een slice `[rijen, kolommen]`. Een **cirkel**, een
               **schuine lijn** of een patroon: twee geneste loops en een `if`.
            4. Denk aan de **volgorde**: wat je laatst tekent, ligt bovenaan. Zet kanalen die
               0 moeten worden terug op 0.
            5. Gebruik `breedte` en `hoogte`, geen vaste getallen.
            """,
        ),
    ],
    "oefeningen": [
        # ---------------- Deel B: gesloten vragen ----------------
        voorspel(
            """
            x = 10

            def f(y):
                x = y * 2
                return x + 1

            def g():
                global x
                x = x + 5

            print(f(3), x)
            g()
            print(f(x), x)
            """,
            """
            In f is x **lokaal**: f(3) geeft 7, de globale x blijft 10. g past met `global` de globale x aan: 15.
            Dan f(15) = 31, en x is nog altijd 15.
            """,
            boek=B,
        ),
        voorspel(
            """
            def voeg_toe(lijst, waarde):
                lijst.append(waarde)
                lijst = [0]
                lijst.append(waarde)
                return lijst

            a = [1, 2]
            b = voeg_toe(a, 3)
            print(a)
            print(b)
            """,
            """
            De eerste `append` verandert de list van a (de parameter wijst naar dezelfde list). Daarna wijst de
            lokale variabele `lijst` naar een **nieuwe** list `[0]`; a merkt daar niets van.
            """,
            boek=B,
        ),
        voorspel(
            """
            import copy
            a = [[1, 2], [3, 4]]
            b = a
            c = a.copy()
            d = copy.deepcopy(a)
            a[0].append(5)
            a.append([6])
            print(b)
            print(c)
            print(d)
            """,
            """
            b is dezelfde list als a: alles verandert mee. c is een ondiepe kopie: de binnenste list `[1, 2]`
            wordt gedeeld (dus de 5 komt erbij), maar `[6]` komt alleen bij a. d is een diepe kopie: niets verandert.
            """,
            boek=B,
        ),
        voorspel(
            """
            import copy
            d = {"a": [1], "b": 2}
            e = d.copy()
            f = copy.deepcopy(d)
            e["b"] = 3
            e["a"].append(4)
            f["a"].append(5)
            print(d)
            print(e)
            print(f)
            """,
            """
            `e["b"] = 3` verandert alleen e. Maar d en e delen de list bij "a", dus de 4 zit in beide. f heeft
            een eigen kopie van alles.
            """,
            boek=B,
        ),
        voorspel(
            """
            s = "computationeel"
            t = ""
            for i in range(0, len(s), 3):
                t += s[i].upper()
            print(t)
            print(s[-4:], s[::4])
            """,
            """
            `range(0, 14, 3)` geeft 0, 3, 6, 9 en 12: de letters c, p, a, o en e. `s[-4:]` zijn de laatste vier
            letters, `s[::4]` elke vierde letter vanaf 0 (posities 0, 4, 8 en 12).
            """,
            boek=B,
        ),
        voorspel(
            """
            tekst = "de kat en de hond en de vis"
            telling = {}
            for w in tekst.split():
                telling[w] = telling.get(w, 0) + 1
            print(telling["de"], len(telling))
            for w in sorted(telling):
                if telling[w] > 1:
                    print(w, telling[w])
            """,
            "Vijf verschillende woorden; \"de\" komt 3 keer voor en \"en\" 2 keer. `sorted` geeft de keys in alfabetische volgorde.",
            boek=B,
        ),
        voorspel(
            """
            n = 0
            i = 0
            while i < 10:
                i += 1
                if i % 3 == 0:
                    continue
                if i > 7:
                    break
                n += i
            print(i, n)
            """,
            "n telt 1, 2, 4, 5 en 7 op (3 en 6 worden overgeslagen door `continue`): 19. Bij i = 8 stopt `break` de loop.",
            boek=B,
        ),
        voorspel(
            """
            def min_max(getallen):
                klein = groot = getallen[0]
                for g in getallen[1:]:
                    if g < klein:
                        klein = g
                    elif g > groot:
                        groot = g
                return klein, groot

            a, b = min_max([4, 9, 1, 7])
            t = min_max([3])
            print(a, b, t)
            """,
            "Twee retourwaarden zijn een **tuple**. Met `a, b = ...` pak je ze uit; t blijft de tuple `(3, 3)`.",
            boek=B,
        ),
        voorspel(
            """
            m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
            s = 0
            for i in range(len(m)):
                s += m[i][len(m) - 1 - i]
            print(s)
            print([rij[1] for rij in m])
            """,
            "De andere diagonaal: `m[0][2]`, `m[1][1]` en `m[2][0]`, dus 3 + 5 + 7 = 15. De list comprehension neemt uit elke rij het element op positie 1.",
            boek=B,
        ),
        keuze(
            "Wat toont dit programma?",
            [
                "`1` en daarna een NameError",
                "`3` en daarna `3`",
                "`1` en daarna `1`",
                "`3` en daarna een NameError",
            ],
            0,
            """
            `aantal` is een **lokale** variabele: bij elke aanroep begint ze opnieuw op 0, dus `teller()` geeft
            altijd 1. Na de functie bestaat `aantal` niet meer: `print(aantal)` geeft een NameError.
            """,
            code="""
            def teller():
                aantal = 0
                aantal += 1
                return aantal

            teller()
            teller()
            print(teller())
            print(aantal)
            """,
            boek=B,
        ),
        voorspel(
            """
            woorden = ["Python", "op", "papier", "is", "plezant"]
            lang = [w.lower() for w in woorden if len(w) > 2]
            print(lang)
            print("-".join([w[0] for w in lang]))
            """,
            "Alleen woorden van meer dan 2 letters, in kleine letters. `join` plakt de eerste letters aan elkaar met een streepje.",
            boek=B,
        ),
        kort(
            "Hoeveel keer toont dit programma een `x`?",
            [9],
            "Voor i = 0 loopt j van 0 tot 3 (4 keer), voor i = 1 van 1 tot 3 (3 keer), voor i = 2 van 2 tot 3 (2 keer): 4 + 3 + 2 = 9.",
            code="""
            for i in range(3):
                for j in range(i, 4):
                    print("x")
            """,
            boek=B,
        ),
        voorspel(
            """
            t = (1, [2, 3])
            t[1].append(4)
            print(t)
            a = (5, 6)
            a = a + (7,)
            print(a, len(a))
            """,
            """
            Een tuple kan je niet veranderen, maar de list **in** de tuple wel. `a + (7,)` maakt een **nieuwe**
            tuple en zet a daarnaar.
            """,
            boek=B,
        ),
        voorspel(
            """
            def maal(lijst, n=2):
                nieuw = []
                for x in lijst:
                    nieuw.append(x * n)
                return nieuw

            a = [1, "b", [3]]
            print(maal(a))
            print(maal(a, 3)[1], a)
            """,
            """
            `*` herhaalt tekst en lists: `"b" * 2` is `"bb"` en `[3] * 2` is `[3, 3]`. De functie maakt een nieuwe
            list, dus a blijft hetzelfde.
            """,
            boek=B,
        ),
        # ---------------- Algoritme 1 ----------------
        schrijf(
            """
            **Klassement.** Vraag telkens een naam en een score, tot de gebruiker als naam niets ingeeft (Enter).
            Toon daarna het klassement van hoog naar laag, en het gemiddelde afgerond op 1 cijfer na de komma.
            Bij Jan 15, Bill 11 en Amy 19 verschijnt:

            `1. Amy 19`, `2. Jan 15`, `3. Bill 11` (elk op een eigen regel) en `Gemiddelde: 15.0`.
            Schrijf minstens een functie `inlezen()` en een functie `toon_klassement(deelnemers)`.
            """,
            """
            def inlezen():
                deelnemers = []
                while True:
                    naam = input("Naam: ")
                    if naam == "":
                        break
                    score = int(input("Score: "))
                    deelnemers.append((naam, score))
                return deelnemers

            def toon_klassement(deelnemers):
                lijst = []
                for naam, score in deelnemers:
                    lijst.append((score, naam))
                lijst.sort(reverse=True)
                plaats = 1
                for score, naam in lijst:
                    print(str(plaats) + ".", naam, score)
                    plaats += 1

            deelnemers = inlezen()
            toon_klassement(deelnemers)
            totaal = 0
            for naam, score in deelnemers:
                totaal += score
            print("Gemiddelde:", round(totaal / len(deelnemers), 1))
            """,
            """
            Een trucje: zet de score **vooraan** in een tuple, dan sorteert `sort()` op de score. Met
            `reverse=True` komt de hoogste eerst. `str(plaats) + "."` zorgt dat er geen spatie voor het punt komt.
            """,
            ptests=[(["Jan", "15", "Bill", "11", "Amy", "19", ""], "1. Amy 19\n2. Jan 15\n3. Bill 11\nGemiddelde: 15.0"),
                    (["Zeb", "17", ""], "1. Zeb 17\nGemiddelde: 17.0"),
                    (["A", "10", "B", "13", ""], "1. B 13\n2. A 10\nGemiddelde: 11.5")],
            boek=A1,
        ),
        schrijf(
            """
            **Woorden tellen.** Schrijf een functie `tel_woorden(tekst)` die een dictionary teruggeeft met per
            woord (in kleine letters) hoe vaak het voorkomt. De leestekens `. , ! ?` tellen niet mee.
            Schrijf ook `meest_voorkomend(telling)`: het woord dat het vaakst voorkomt; bij een gelijkspel het
            woord dat alfabetisch eerst komt.
            """,
            """
            def tel_woorden(tekst):
                for teken in ".,!?":
                    tekst = tekst.replace(teken, "")
                telling = {}
                for woord in tekst.lower().split():
                    if woord in telling:
                        telling[woord] += 1
                    else:
                        telling[woord] = 1
                return telling

            def meest_voorkomend(telling):
                beste = None
                for woord in sorted(telling):
                    if beste is None or telling[woord] > telling[beste]:
                        beste = woord
                return beste
            """,
            """
            Haal eerst de leestekens weg met `replace`, dan `lower()` en `split()`. Voor het gelijkspel: loop over de
            woorden in **alfabetische** volgorde en vervang de beste alleen bij een strikt grotere telling.
            """,
            tests=[('tel_woorden("De kat en de hond.")', {"de": 2, "kat": 1, "en": 1, "hond": 1}),
                   ('tel_woorden("Ja, ja! Nee?")', {"ja": 2, "nee": 1}),
                   ('meest_voorkomend({"de": 2, "kat": 1, "en": 2})', "de"),
                   ('meest_voorkomend(tel_woorden("b a b a c"))', "a")],
            boek=A1,
        ),
        schrijf(
            """
            **Magisch vierkant.** Schrijf een functie `is_magisch(m)` voor een vierkante matrix (een list van
            lists). Ze geeft `True` als de som van elke rij, elke kolom en beide diagonalen gelijk is, en anders
            `False`.
            """,
            """
            def is_magisch(m):
                n = len(m)
                doel = sum(m[0])
                for i in range(n):
                    rij = 0
                    kolom = 0
                    for j in range(n):
                        rij += m[i][j]
                        kolom += m[j][i]
                    if rij != doel or kolom != doel:
                        return False
                diag1 = 0
                diag2 = 0
                for i in range(n):
                    diag1 += m[i][i]
                    diag2 += m[i][n - 1 - i]
                return diag1 == doel and diag2 == doel
            """,
            """
            Neem de som van de eerste rij als doel. In één dubbele loop tel je rij i (`m[i][j]`) en kolom i
            (`m[j][i]`). De andere diagonaal is `m[i][n - 1 - i]`. Geef `False` terug zodra er iets niet klopt.
            """,
            tests=[("is_magisch([[2, 7, 6], [9, 5, 1], [4, 3, 8]])", True),
                   ("is_magisch([[1, 2, 3], [4, 5, 6], [7, 8, 9]])", False),
                   ("is_magisch([[1, 2, 3], [2, 3, 1], [3, 1, 2]])", False),
                   ("is_magisch([[16, 3, 2, 13], [5, 10, 11, 8], [9, 6, 7, 12], [4, 15, 14, 1]])", True)],
            boek=A1,
        ),
        schrijf(
            f"""
            **Kassa.** Gebruik `{PRIJZEN}`. Vraag productnamen tot de gebruiker `stop` typt. Een onbekend
            product geeft `Onbekend product: ...`. Toon op het einde `Totaal: ... euro`. Is het totaal meer dan
            20 euro, dan krijg je 2 euro korting: toon dan ook `Na korting: ... euro`.
            """,
            f"""
            {PRIJZEN}

            totaal = 0
            product = input("Product: ")
            while product != "stop":
                if product in prijzen:
                    totaal += prijzen[product]
                else:
                    print("Onbekend product:", product)
                product = input("Product: ")
            print("Totaal:", totaal, "euro")
            if totaal > 20:
                totaal -= 2
                print("Na korting:", totaal, "euro")
            """,
            """
            Een while loop die stopt bij `stop`. Met `in` kijk je of het product een key van de dictionary is,
            met `prijzen[product]` haal je de prijs op.
            """,
            ptests=[(["brood", "kaas", "appel", "stop"], "Totaal: 7.75 euro"),
                    (["kaas", "kaas", "kaas", "kaas", "kaas", "stop"], "Totaal: 23.75 euro\nNa korting: 21.75 euro"),
                    (["melkk", "melk", "stop"], "Onbekend product: melkk\nTotaal: 1.25 euro")],
            start=PRIJZEN,
            boek=A1,
        ),
        # ---------------- Algoritme 2 ----------------
        schrijf(
            """
            **Schotse vlag.** Een blauwe achtergrond (0, 94, 184) met twee witte diagonalen. Gebruik
            `m = hoogte / breedte` en `dikte = 2`: een pixel ligt op een diagonaal als
            `abs(y - m * x) < dikte / 2` of `abs(y - (hoogte - m * x)) < dikte / 2`.
            """,
            skelet("""
            g_out[:, :] = 94
            b_out[:, :] = 184
            m = hoogte / breedte
            dikte = 2
            for y in range(hoogte):
                for x in range(breedte):
                    if abs(y - m * x) < dikte / 2 or abs(y - (hoogte - m * x)) < dikte / 2:
                        r_out[y, x] = 255
                        g_out[y, x] = 255
                        b_out[y, x] = 255
            """),
            "Eerst de achtergrond met slices, dan de diagonalen zoals in labo 6. Wit = 255 in alle drie de kleuren.",
            start=skelet(),
            beeldtests=[[]],
            boek=A2,
        ),
        schrijf(
            """
            **Doelwit.** Op een zwarte achtergrond, rond het midden (`breedte // 2`, `hoogte // 2`): een rode
            (255, 0, 0) schijf met straal 10, dan een witte ring tot 20, een rode tot 30, een witte tot 40 en een
            rode tot 50. Een pixel op afstand d hoort bij de ring waar d **kleiner** is dan de buitenrand.
            Tip: vergelijk het **kwadraat** van de afstand, dan heb je geen wortel nodig.
            """,
            skelet("""
            mx = breedte // 2
            my = hoogte // 2
            for y in range(hoogte):
                for x in range(breedte):
                    d2 = (x - mx) ** 2 + (y - my) ** 2
                    if d2 < 10 ** 2 or 20 ** 2 <= d2 < 30 ** 2 or 40 ** 2 <= d2 < 50 ** 2:
                        r_out[y, x] = 255
                    elif d2 < 50 ** 2:
                        r_out[y, x] = 255
                        g_out[y, x] = 255
                        b_out[y, x] = 255
            """),
            """
            `d2` is het kwadraat van de afstand tot het midden. De rode zones zijn d2 < 10², 20² ≤ d2 < 30² en
            40² ≤ d2 < 50²; de rest binnen 50 is wit. Je kan het ook met een ringnummer doen, zolang dezelfde
            pixels dezelfde kleur krijgen.
            """,
            start=skelet(),
            beeldtests=[[]],
            boek=A2,
        ),
        schrijf(
            """
            **Driehoek.** Kleur alle pixels **onder** de diagonaal van linksboven naar rechtsonder groen
            (0, 255, 0): dat zijn de pixels met `y > m * x`, met `m = hoogte / breedte`. De rest blijft zwart.
            """,
            skelet("""
            m = hoogte / breedte
            for y in range(hoogte):
                for x in range(breedte):
                    if y > m * x:
                        g_out[y, x] = 255
            """),
            "Rij 0 is bovenaan, dus \"onder de diagonaal\" betekent een **grotere** y. Let op `>` en niet `>=`.",
            start=skelet(),
            beeldtests=[[]],
            boek=A2,
        ),
        keuze_beeld(
            "Een slice kan ook een **stap** hebben. Welke afbeelding maakt deze code?",
            """
            r_out[::20, :] = 255
            g_out[::20, :] = 255
            b_out[::20, :] = 255
            """,
            [
                """
                r_out[:, ::20] = 255
                g_out[:, ::20] = 255
                b_out[:, ::20] = 255
                """,
                """
                r_out[:20, :] = 255
                g_out[:20, :] = 255
                b_out[:20, :] = 255
                """,
                """
                r_out[::20, :] = 255
                g_out[::20, :] = 255
                b_out[::20, :] = 255
                """,
                """
                r_out[::20, ::20] = 255
                g_out[::20, ::20] = 255
                b_out[::20, ::20] = 255
                """,
            ],
            2,
            "`::20` als **rij**-index: rij 0, 20, 40, ... over alle kolommen. Dat zijn witte horizontale lijnen om de 20 pixels.",
            boek=A2,
        ),
        schrijf(
            """
            **Raster.** Teken witte lijnen van 1 pixel dik op elke rij én elke kolom waarvan het nummer deelbaar
            is door 20 (rij 0, 20, 40, ... en kolom 0, 20, 40, ...). De rest blijft zwart.
            """,
            skelet("""
            for kanaal in (r_out, g_out, b_out):
                kanaal[::20, :] = 255
                kanaal[:, ::20] = 255
            """),
            """
            Met een slice met stap: `[::20, :]` voor de rijen en `[:, ::20]` voor de kolommen. Met twee geneste
            loops en `if y % 20 == 0 or x % 20 == 0:` kan het ook.
            """,
            start=skelet(),
            beeldtests=[[]],
            boek=A2,
        ),
        schrijf(
            """
            **Vierkant met een rand.** Vraag de rij en de kolom van de linkerbovenhoek en de grootte (in pixels).
            Teken een geel (255, 255, 0) vierkant met een rode (255, 0, 0) rand van 2 pixels breed. De rand hoort
            bij het vierkant: het hele vierkant, rand inbegrepen, is `grootte` × `grootte` pixels.
            """,
            skelet("""
            rij = int(input("Rij: "))
            kol = int(input("Kolom: "))
            grootte = int(input("Grootte: "))
            r_out[rij:rij + grootte, kol:kol + grootte] = 255
            g_out[rij + 2:rij + grootte - 2, kol + 2:kol + grootte - 2] = 255
            """),
            """
            Teken eerst het hele vierkant rood, en maak dan het binnenste geel door er groen bij te zetten. Het
            binnenste begint 2 pixels verder en stopt 2 pixels vroeger, in beide richtingen.
            """,
            start=skelet(),
            beeldtests=[["20", "30", "40"], ["70", "120", "30"]],
            boek=A2,
        ),
    ],
}
