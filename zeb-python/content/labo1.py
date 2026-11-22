from helpers import les, voorspel, keuze, fout, aanvullen, schrijf

NIVEAU = {
    "key": "labo1",
    "titel": "Labo 1 op papier",
    "kort": "inleiding, rekenen, condities",
    "hoofdstuk": "3 tot 6 · labo 1",
    "spiek": ["input", "conversions", "maths", "conditional"],
    "doel": "De oefeningen van labo 1 opnieuw maken, nu op papier zoals op het examen.",
    "uitleg": [
        les(
            "Een labo-opgave op papier aanpakken",
            """
            Op het examen moet je zelf een algoritme schrijven (2 × 5 punten). De
            labo-opgaves zijn daar volgens de prof **representatief** voor. Maak ze
            dus nog eens, maar nu zonder computer:
            1. **Lees de opgave** en kijk naar het voorbeeld van de uitvoer: wat gaat
               erin (`input`), wat komt eruit (`print`)?
            2. **Schrijf de stappen in gewone taal** onder elkaar.
            3. **Schrijf de code** op papier.
            4. **Test met de hand** met het voorbeeld uit de opgave, en met een
               randgeval (0, een negatief getal, twee gelijke getallen, ...).
            5. Pas dan typ je je code over om ze te laten controleren.

            Let op de uitvoer: de computer controleert ze letterlijk. Bij elke opgave
            staat precies wat er moet verschijnen.
            """,
        ),
    ],
    "oefeningen": [
        schrijf(
            """
            Vraag het geboortejaar en toon de leeftijd in het jaar 2030.
            Bij 2008 verschijnt: `In 2030 ben je 22 jaar.`
            """,
            """
            jaar = int(input("Geef jouw geboortejaar in : "))
            print("In 2030 ben je", 2030 - jaar, "jaar.")
            """,
            "Met komma's in `print` komen de spaties vanzelf; het punt plak je aan `\"jaar.\"`.",
            ptests=[(["2008"], "In 2030 ben je 22 jaar."), (["1975"], "In 2030 ben je 55 jaar.")],
            boek="Labo 1, oefening 1",
        ),
        schrijf(
            """
            Lees 3 gehele getallen in en toon het gemiddelde (een reëel getal).
            Toon het daarna een tweede keer, afgerond op 2 cijfers na de komma.
            Bij 1, 2 en 2 verschijnt `1.6666666666666667` en daaronder `1.67`.
            """,
            """
            a = int(input("Getal 1: "))
            b = int(input("Getal 2: "))
            c = int(input("Getal 3: "))
            gemiddelde = (a + b + c) / 3
            print(gemiddelde)
            print(round(gemiddelde, 2))
            """,
            "Met `/` krijg je altijd een float. Haakjes rond de som niet vergeten!",
            ptests=[(["1", "2", "2"], "1.6666666666666667\n1.67"), (["4", "5", "6"], "5.0\n5.0")],
            boek="Labo 1, oefening 2",
        ),
        schrijf(
            """
            Lees een tijd in seconden in en zet ze om naar dagen, uren, minuten en de
            resterende seconden. Bij 100000 verschijnen vier regels:
            - `Dagen : 1`
            - `Uren : 3`
            - `Minuten : 46`
            - `Seconden : 40`
            """,
            """
            tijd = int(input("Geef een tijd in : "))
            dagen = tijd // 86400
            rest = tijd % 86400
            uren = rest // 3600
            rest = rest % 3600
            minuten = rest // 60
            seconden = rest % 60
            print("Dagen :", dagen)
            print("Uren :", uren)
            print("Minuten :", minuten)
            print("Seconden :", seconden)
            """,
            "Een dag heeft 24 · 60 · 60 = 86400 seconden, een uur 3600. Telkens `//` voor het aantal en `%` voor de rest.",
            ptests=[(["100000"], "Dagen : 1\nUren : 3\nMinuten : 46\nSeconden : 40"),
                    (["59"], "Dagen : 0\nUren : 0\nMinuten : 0\nSeconden : 59")],
            boek="Labo 1, oefening 3",
        ),
        schrijf(
            """
            Lees 2 gehele getallen in en zeg welk het grootste is. Ze kunnen ook gelijk zijn.
            Bij 103 en 200 verschijnt: `Het eerste getal 103 is kleiner dan het tweede 200.`
            Is het eerste groter: `Het eerste getal 200 is groter dan het tweede 103.`
            Zijn ze gelijk: `Beide getallen zijn gelijk.`
            """,
            """
            a = int(input("Geef een eerste getal in : "))
            b = int(input("Geef een tweede getal in : "))
            if a < b:
                print("Het eerste getal", a, "is kleiner dan het tweede", str(b) + ".")
            elif a > b:
                print("Het eerste getal", a, "is groter dan het tweede", str(b) + ".")
            else:
                print("Beide getallen zijn gelijk.")
            """,
            "Drie gevallen, dus `if / elif / else`. Het punt na het getal plak je vast met `str(b) + \".\"`.",
            ptests=[(["103", "200"], "Het eerste getal 103 is kleiner dan het tweede 200."),
                    (["200", "103"], "Het eerste getal 200 is groter dan het tweede 103."),
                    (["7", "7"], "Beide getallen zijn gelijk.")],
            boek="Labo 1, oefening 4",
        ),
        schrijf(
            """
            Lees een geheel getal in en zeg of het even of oneven is:
            `Het ingegeven getal is oneven.` of `Het ingegeven getal is even.`
            """,
            """
            getal = int(input("Geef een getal in : "))
            if getal % 2 == 0:
                print("Het ingegeven getal is even.")
            else:
                print("Het ingegeven getal is oneven.")
            """,
            "Even betekent: rest 0 bij deling door 2.",
            ptests=[(["13"], "Het ingegeven getal is oneven."), (["8"], "Het ingegeven getal is even."),
                    (["0"], "Het ingegeven getal is even.")],
            boek="Labo 1, oefening 5",
        ),
        schrijf(
            """
            Lees de 3 zijden van een driehoek in, in willekeurige volgorde, en onderzoek met
            Pythagoras of het een rechthoekige driehoek is. Toon
            `Dit zijn de zijden van een rechthoekige driehoek.` of
            `Dit zijn GEEN zijden van een rechthoekige driehoek.`
            """,
            """
            x = int(input("x: "))
            y = int(input("y: "))
            z = int(input("z: "))
            if x * x + y * y == z * z or x * x + z * z == y * y or y * y + z * z == x * x:
                print("Dit zijn de zijden van een rechthoekige driehoek.")
            else:
                print("Dit zijn GEEN zijden van een rechthoekige driehoek.")
            """,
            """
            "In willekeurige volgorde" betekent: je weet niet welke zijde de langste is. Test dus de
            drie mogelijkheden met `or`. Een andere manier: zoek eerst de grootste met `max()`.
            """,
            ptests=[(["3", "5", "4"], "Dit zijn de zijden van een rechthoekige driehoek."),
                    (["5", "12", "13"], "Dit zijn de zijden van een rechthoekige driehoek."),
                    (["13", "5", "12"], "Dit zijn de zijden van een rechthoekige driehoek."),
                    (["2", "3", "4"], "Dit zijn GEEN zijden van een rechthoekige driehoek.")],
            boek="Labo 1, oefening 6",
        ),
        schrijf(
            """
            Vraag hoeveel uren iemand deze week gewerkt heeft en toon:
            - `geen overuren` als het 38 uur of minder is
            - `overuren` als het meer dan 38 en hoogstens 60 is
            - `dubbele overuren` als het meer dan 60 is
            """,
            """
            uren = float(input("Gewerkte uren: "))
            if uren <= 38:
                print("geen overuren")
            elif uren <= 60:
                print("overuren")
            else:
                print("dubbele overuren")
            """,
            "Bij `elif uren <= 60` weet je al dat de uren boven 38 liggen, dus dat hoef je niet opnieuw te testen.",
            ptests=[(["38"], "geen overuren"), (["39"], "overuren"), (["60"], "overuren"), (["61"], "dubbele overuren")],
            boek="Labo 1, oefening 7",
        ),
        schrijf(
            """
            Lees een dag, maand en jaar in (gehele getallen) en onderzoek of de datum geldig is.
            Toon bijvoorbeeld `29/2/2026 is GEEN geldige datum !` of `29/2/2024 is een geldige datum !`
            Denk aan de schrikkeljaren: februari heeft dan 29 dagen.
            """,
            """
            dag = int(input("Dag : "))
            maand = int(input("Maand : "))
            jaar = int(input("Jaar : "))
            schrikkel = (jaar % 4 == 0 and jaar % 100 != 0) or jaar % 400 == 0
            if maand in (1, 3, 5, 7, 8, 10, 12):
                max_dag = 31
            elif maand in (4, 6, 9, 11):
                max_dag = 30
            elif maand == 2:
                if schrikkel:
                    max_dag = 29
                else:
                    max_dag = 28
            else:
                max_dag = 0
            datum = str(dag) + "/" + str(maand) + "/" + str(jaar)
            if 1 <= dag <= max_dag:
                print(datum, "is een geldige datum !")
            else:
                print(datum, "is GEEN geldige datum !")
            """,
            """
            Bepaal eerst hoeveel dagen de maand heeft (een ongeldige maand krijgt 0), en test dan
            of de dag tussen 1 en dat maximum ligt. Zo hou je het overzichtelijk.
            """,
            ptests=[(["29", "2", "2026"], "29/2/2026 is GEEN geldige datum !"),
                    (["29", "2", "2024"], "29/2/2024 is een geldige datum !"),
                    (["31", "4", "2026"], "31/4/2026 is GEEN geldige datum !"),
                    (["31", "12", "2026"], "31/12/2026 is een geldige datum !"),
                    (["10", "13", "2026"], "10/13/2026 is GEEN geldige datum !"),
                    (["29", "2", "1900"], "29/2/1900 is GEEN geldige datum !")],
            boek="Labo 1, oefening 8",
            uitdaging=True,
        ),
    ],
}
