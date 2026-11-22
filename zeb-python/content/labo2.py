from helpers import les, voorspel, keuze, fout, aanvullen, schrijf

NIVEAU = {
    "key": "labo2",
    "titel": "Labo 2 op papier",
    "kort": "while, for, sentinel, loop-and-a-half",
    "hoofdstuk": "7 · labo 2",
    "spiek": ["while", "for", "range", "loop-control"],
    "doel": "De oefeningen van labo 2 opnieuw maken, nu op papier zoals op het examen.",
    "uitleg": [
        les(
            "Een reeks getallen inlezen: sentinel of lege invoer",
            """
            In labo 2 lees je vaak een **reeks** getallen in, zonder dat je weet hoeveel.
            Twee manieren om te stoppen:
            - met een **sentinel**: een afgesproken waarde, zoals 0, die het einde
              aangeeft (en zelf niet meetelt);
            - met **lege invoer** (enkel Enter): de **loop-and-a-half**,
              `while True` met een `break`.

            Let op: `input()` geeft bij enkel Enter de lege string `""` terug. Test daarop
            **voor** je `int()` gebruikt, anders krijg je een ValueError.
            """,
            """
            som = 0
            while True:
                getal_string = input("Getal: ")
                if getal_string == "":
                    break
                som += int(getal_string)
            print("Som:", som)
            """,
            inputs=["4", "-1", "7", ""],
            papier="Hier typte de gebruiker 4, -1, 7 en dan enkel Enter.",
        ),
    ],
    "oefeningen": [
        schrijf(
            """
            Lees een geheel getal in en toon zijn delers op één regel. Gebruik een **while loop**.
            Bij 12 verschijnt: `Delers : 1 2 3 4 6 12`
            """,
            """
            getal = int(input("Geef een getal in : "))
            print("Delers :", end="")
            d = 1
            while d <= getal:
                if getal % d == 0:
                    print("", d, end="")
                d += 1
            print()
            """,
            """
            Met `end=""` blijft alles op één regel. Een andere manier: verzamel de delers eerst in
            een string en print die op het einde.
            """,
            ptests=[(["12"], "Delers : 1 2 3 4 6 12"), (["7"], "Delers : 1 7"), (["1"], "Delers : 1")],
            verboden=["for "],
            boek="Labo 2, oefening 1",
        ),
        schrijf(
            """
            Dezelfde opgave, maar nu met een **for loop**: toon de delers van een getal op één regel.
            Bij 12 verschijnt: `Delers : 1 2 3 4 6 12`
            """,
            """
            getal = int(input("Geef een getal in : "))
            print("Delers :", end="")
            for d in range(1, getal + 1):
                if getal % d == 0:
                    print("", d, end="")
            print()
            """,
            "`range(1, getal + 1)`: de +1 is nodig om het getal zelf mee te nemen.",
            ptests=[(["12"], "Delers : 1 2 3 4 6 12"), (["7"], "Delers : 1 7")],
            verboden=["while "],
            boek="Labo 2, oefening 2",
        ),
        schrijf(
            """
            Hoger-lager. In het labo is het te raden getal een toevalsgetal `randint(1, 10)`.
            Om te kunnen testen gebruik je hier `geheim = 4`. De speler gokt tot het juist is;
            na elke gok toon je `Hoger !`, `Lager !` of `Juist geraden !`. Daarna:
            `Je hebt het getal geraden in 3 pogingen !` (met het juiste aantal).
            """,
            """
            geheim = 4
            pogingen = 0
            while True:
                gok = int(input("Doe een gok : "))
                pogingen += 1
                if gok < geheim:
                    print("Hoger !")
                elif gok > geheim:
                    print("Lager !")
                else:
                    print("Juist geraden !")
                    break
            print("Je hebt het getal geraden in", pogingen, "pogingen !")
            """,
            """
            Je weet niet hoeveel pogingen er nodig zijn, dus een while loop. Tel elke poging,
            ook de juiste. Op het examen of in het labo vervang je `geheim = 4` door
            `geheim = randint(1, 10)` (met `from random import randint`).
            """,
            ptests=[(["6", "3", "4"], "Lager !\nHoger !\nJuist geraden !\nJe hebt het getal geraden in 3 pogingen !"),
                    (["4"], "Juist geraden !\nJe hebt het getal geraden in 1 pogingen !")],
            start="geheim = 4",
            boek="Labo 2, oefening 3",
        ),
        schrijf(
            """
            Lees een reeks positieve en negatieve getallen in. De reeks eindigt met 0 (sentinel).
            Toon daarna de som van de positieve en de som van de negatieve getallen:
            `Som positief : 12` en `Som negatief : -5`
            """,
            """
            som_pos = 0
            som_neg = 0
            getal = int(input("Getal: "))
            while getal != 0:
                if getal > 0:
                    som_pos += getal
                else:
                    som_neg += getal
                getal = int(input("Getal: "))
            print("Som positief :", som_pos)
            print("Som negatief :", som_neg)
            """,
            "Lees het eerste getal vóór de loop en het volgende op het einde van de loop: zo telt de 0 nooit mee.",
            ptests=[(["5", "-2", "7", "-3", "0"], "Som positief : 12\nSom negatief : -5"),
                    (["0"], "Som positief : 0\nSom negatief : 0")],
            boek="Labo 2, oefening 4",
        ),
        schrijf(
            """
            Lees een reeks getallen in, die eindigt met 0 (sentinel). Toon het grootste en het
            kleinste getal, en hoe vaak elk voorkomt:
            `Grootste : 9 (2 keer)` en `Kleinste : -3 (1 keer)`.
            Je mag aannemen dat er minstens één getal is.
            """,
            """
            getal = int(input("Getal: "))
            grootste = getal
            kleinste = getal
            aantal_g = 0
            aantal_k = 0
            while getal != 0:
                if getal > grootste:
                    grootste = getal
                    aantal_g = 0
                if getal == grootste:
                    aantal_g += 1
                if getal < kleinste:
                    kleinste = getal
                    aantal_k = 0
                if getal == kleinste:
                    aantal_k += 1
                getal = int(input("Getal: "))
            print("Grootste :", grootste, "(" + str(aantal_g) + " keer)")
            print("Kleinste :", kleinste, "(" + str(aantal_k) + " keer)")
            """,
            """
            Vind je een **nieuw** grootste getal, dan begint de teller opnieuw (bij 0, en meteen
            daarna +1). Is het getal gelijk aan het grootste, dan tel je 1 bij.
            """,
            ptests=[(["9", "2", "-3", "9", "4", "0"], "Grootste : 9 (2 keer)\nKleinste : -3 (1 keer)"),
                    (["5", "0"], "Grootste : 5 (1 keer)\nKleinste : 5 (1 keer)")],
            boek="Labo 2, oefening 5",
            uitdaging=True,
        ),
        schrijf(
            """
            Zelfde opgave, maar nu is 0 een gewoon getal. De invoer stopt als de gebruiker
            **niets** ingeeft (enkel Enter). Gebruik een loop-and-a-half (`while True` ... `break`).
            Toon `Grootste : ... (... keer)` en `Kleinste : ... (... keer)`.
            """,
            """
            grootste = None
            kleinste = None
            aantal_g = 0
            aantal_k = 0
            while True:
                tekst = input("Getal: ")
                if tekst == "":
                    break
                getal = int(tekst)
                if grootste is None or getal > grootste:
                    grootste = getal
                    aantal_g = 0
                if getal == grootste:
                    aantal_g += 1
                if kleinste is None or getal < kleinste:
                    kleinste = getal
                    aantal_k = 0
                if getal == kleinste:
                    aantal_k += 1
            print("Grootste :", grootste, "(" + str(aantal_g) + " keer)")
            print("Kleinste :", kleinste, "(" + str(aantal_k) + " keer)")
            """,
            """
            Omdat er geen getal vóór de loop gelezen wordt, start je met `None` ("nog niets").
            Test eerst op de lege string, pas daarna gebruik je `int()`.
            """,
            ptests=[(["0", "4", "0", "-2", ""], "Grootste : 4 (1 keer)\nKleinste : -2 (1 keer)"),
                    (["3", "3", ""], "Grootste : 3 (2 keer)\nKleinste : 3 (2 keer)")],
            boek="Labo 2, oefening 6",
            uitdaging=True,
        ),
        schrijf(
            """
            Vraag een getal n en toon de eerste n Fibonacci-getallen op één regel, gescheiden
            door een spatie. Gebruik **geen** list. Bij 10 verschijnt: `1 1 2 3 5 8 13 21 34 55`
            """,
            """
            n = int(input("Geef een waarde voor n in : "))
            a = 1
            b = 1
            for i in range(n):
                if i > 0:
                    print(" ", end="")
                print(a, end="")
                a, b = b, a + b
            print()
            """,
            """
            Twee variabelen volstaan: het huidige getal en het volgende. `a, b = b, a + b`
            schuift ze tegelijk op. De spatie zet je **voor** elk getal behalve het eerste.
            """,
            ptests=[(["10"], "1 1 2 3 5 8 13 21 34 55"), (["1"], "1"), (["3"], "1 1 2")],
            verboden=["["],
            boek="Labo 2, oefening 7",
        ),
    ],
}
