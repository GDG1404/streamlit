from helpers import les, voorspel, keuze, kort

NIVEAU = {
    "key": "theorie-rest",
    "titel": "Theorie: paswoorden, complexiteit en AI",
    "kort": "hashing, O-notatie, LLM's",
    "hoofdstuk": "hoorcollege 10 tot 12",
    "spiek": [],
    "doel": "Je weet hoe paswoorden veilig bewaard worden, je kan de complexiteit van een algoritme inschatten, en je kent de basis van AI en LLM's.",
    "uitleg": [
        les(
            "Paswoorden bewaren: hashing",
            """
            *Niet uit het boek; vergelijk met je notities van hoorcollege 10.*
            Een website mag paswoorden **nooit** zelf bewaren. Ze bewaart een **hash**:
            - een hashfunctie maakt van elke tekst een code met een vaste lengte
            - dezelfde invoer geeft **altijd** dezelfde hash
            - een kleine wijziging geeft een **totaal andere** hash
            - je kan **niet terugrekenen** van de hash naar het paswoord

            Bij het inloggen berekent de website de hash van wat je intypt en vergelijkt
            die met de bewaarde hash.

            Een **salt** is een willekeurige tekst die per gebruiker aan het paswoord
            toegevoegd wordt vóór het hashen. Twee gebruikers met hetzelfde paswoord
            krijgen zo een andere hash, en vooraf berekende tabellen met hashes
            (*rainbow tables*) werken niet meer.
            """,
            """
            import hashlib
            print(hashlib.sha256(b"geheim").hexdigest()[:16])
            print(hashlib.sha256(b"geheim").hexdigest()[:16])
            print(hashlib.sha256(b"Geheim").hexdigest()[:16])
            """,
        ),
        les(
            "Hoe sterk is een paswoord?",
            """
            Bij een **brute-force**-aanval probeert de aanvaller alle mogelijkheden.
            Het aantal mogelijkheden is:

            **(aantal mogelijke tekens) ^ (lengte)**

            - 4 cijfers: 10⁴ = 10 000
            - 8 kleine letters: 26⁸ ≈ 209 miljard
            - 8 tekens uit kleine letters, hoofdletters en cijfers: 62⁸ ≈ 218 biljoen

            Een extra teken vermenigvuldigt het aantal: **lengte** helpt het meest. Een
            **woordenboekaanval** probeert eerst bestaande woorden en bekende paswoorden.
            Verder helpen: een paswoordbeheerder, en tweestapsverificatie (2FA).
            """,
            """
            print(10 ** 4)
            print(26 ** 8)
            print(62 ** 8)
            """,
        ),
        les(
            "Complexiteit van algoritmen",
            """
            *Niet uit het boek; vergelijk met je notities van hoorcollege 11.*
            De **complexiteit** zegt hoe het aantal stappen groeit als de invoer (met
            grootte n) groter wordt. Je schrijft dat met de **O-notatie**:
            - **O(1)**, constant: een element opzoeken met een index, of in een dictionary
            - **O(log n)**: binair zoeken in een gesorteerde list
            - **O(n)**, lineair: één loop over alle elementen (zoeken, som, maximum)
            - **O(n log n)**: goede sorteeralgoritmen
            - **O(n²)**, kwadratisch: twee geneste loops over alle elementen
            - **O(2ⁿ)**, exponentieel: bijvoorbeeld de naïeve recursieve Fibonacci

            Verdubbelt n, dan duurt O(n) twee keer zo lang, en O(n²) **vier** keer.
            """,
            """
            n = 4
            stappen = 0
            for i in range(n):
                for j in range(n):
                    stappen += 1
            print(stappen)
            """,
        ),
        les(
            "Lineair en binair zoeken",
            """
            **Lineair zoeken** kijkt element per element: in het slechtste geval n stappen.
            **Binair zoeken** werkt alleen op een **gesorteerde** list: je kijkt naar het
            midden en gooit telkens de helft weg. In het slechtste geval zijn dat ongeveer
            log₂(n) stappen: voor 1024 elementen zo'n 10 stappen in plaats van 1024.
            """,
            """
            lst = list(range(0, 2048, 2))
            doel = 1534
            laag, hoog, stappen = 0, len(lst) - 1, 0
            while laag <= hoog:
                stappen += 1
                midden = (laag + hoog) // 2
                if lst[midden] == doel:
                    break
                elif lst[midden] < doel:
                    laag = midden + 1
                else:
                    hoog = midden - 1
            print(len(lst), "elementen, gevonden na", stappen, "stappen")
            """,
        ),
        les(
            "AI, LLM's en vibe coding",
            """
            *Niet uit het boek, en de inhoud van het gastcollege ken ik niet: vergelijk
            met je notities van hoorcollege 12.*
            - Een **LLM** (*large language model*) is een taalmodel dat getraind is op
              enorme hoeveelheden tekst. Het voorspelt telkens het **volgende stukje
              tekst** (een *token*).
            - Het kan heel overtuigend klinken en toch fout zijn: dat heet een
              **hallucinatie**.
            - **Vibe coding**: code laten schrijven door AI op basis van een beschrijving,
              zonder de code zelf goed te lezen. Risico's: fouten die je niet ziet,
              beveiligingslekken, en je leert zelf niet programmeren. Je moet de code
              altijd begrijpen en testen.
            - Daarom is het examen op papier: je moet het zelf kunnen.
            """,
        ),
    ],
    "oefeningen": [
        keuze(
            "Waarom bewaart een website de **hash** van je paswoord en niet het paswoord zelf?",
            [
                "Een hash neemt minder plaats in",
                "Als de database gestolen wordt, kan men uit de hash het paswoord niet terugrekenen",
                "Zo kan de website je paswoord terugsturen als je het vergeet",
                "Een hash is sneller te typen",
            ],
            1,
            "Een hashfunctie werkt maar in één richting. Daarom kan een goede website je paswoord ook nooit terugsturen, alleen resetten.",
        ),
        keuze(
            "Wat is **geen** eigenschap van een goede hashfunctie?",
            [
                "Dezelfde invoer geeft altijd dezelfde hash",
                "Een kleine wijziging geeft een totaal andere hash",
                "Je kan de hash terugrekenen naar de invoer",
                "De hash heeft altijd dezelfde lengte",
            ],
            2,
            "Een hashfunctie is net zo gemaakt dat je niet kan terugrekenen.",
        ),
        keuze(
            "Wat doet een **salt**?",
            [
                "Het versleutelt het paswoord zodat je het kan terugrekenen",
                "Het voegt per gebruiker willekeurige tekst toe vóór het hashen, zodat gelijke paswoorden een andere hash krijgen",
                "Het maakt het paswoord korter",
                "Het controleert of het paswoord sterk genoeg is",
            ],
            1,
            "Door de salt zijn vooraf berekende tabellen met hashes (rainbow tables) nutteloos.",
        ),
        kort("Hoeveel verschillende pincodes van **4 cijfers** bestaan er?", [10 ** 4],
             "10 mogelijke cijfers op 4 plaatsen: 10⁴ = 10 000."),
        kort("Hoeveel paswoorden van **3 kleine letters** (a tot z) bestaan er?", [26 ** 3],
             "26³ = 17 576."),
        keuze(
            "Welk paswoord is het moeilijkst te kraken met brute force?",
            ["Zeb!2008", "groene-fiets-op-zolder", "Aa1!", "qwerty"],
            1,
            "Lengte telt het meest: 22 tekens uit kleine letters en het streepje geeft 27²² mogelijkheden, onvoorstelbaar veel meer dan 8 gemengde tekens (ongeveer 95⁸). `qwerty` staat in elk woordenboek van paswoorden.",
        ),
        keuze(
            "Wat is de complexiteit van één loop die elk element van een list van lengte n één keer bekijkt?",
            ["O(1)", "O(log n)", "O(n)", "O(n²)"],
            2,
            "Het aantal stappen groeit evenredig met n: lineair.",
        ),
        voorspel(
            """
            n = 5
            stappen = 0
            for i in range(n):
                for j in range(n):
                    stappen += 1
            print(stappen)
            """,
            "Twee geneste loops van n keer: n × n = 25 stappen. Dat is O(n²).",
        ),
        voorspel(
            """
            n = 5
            stappen = 0
            for i in range(n):
                for j in range(i):
                    stappen += 1
            print(stappen)
            """,
            "De binnenste loop doet 0, 1, 2, 3 en 4 stappen: samen 10. Dat is ongeveer n²/2, dus nog altijd O(n²).",
        ),
        keuze(
            "Een algoritme met complexiteit **O(n²)** doet 2 seconden over 1000 elementen. Hoe lang ongeveer over **2000** elementen?",
            ["2 seconden", "4 seconden", "8 seconden", "16 seconden"],
            2,
            "n wordt 2 keer zo groot, dus n² wordt 4 keer zo groot: 4 × 2 = 8 seconden.",
        ),
        keuze(
            "Wat is de complexiteit van `d[sleutel]` opzoeken in een dictionary?",
            ["O(1)", "O(log n)", "O(n)", "O(n²)"],
            0,
            "Een dictionary vindt een key meteen, hoe groot ze ook is (cursus 13.5). In een list zoeken met `in` is O(n).",
            boek="13.5",
        ),
        kort("Hoeveel keer kan je **1024** halveren tot je 1 overhoudt? (Dat is ongeveer het aantal stappen van binair zoeken.)", [10],
             "1024 = 2¹⁰, dus 10 keer. Binair zoeken heeft complexiteit O(log n)."),
        keuze(
            "Wat doet een **LLM** zoals ChatGPT of Claude in essentie?",
            [
                "Het zoekt het juiste antwoord op in een database",
                "Het voorspelt telkens het volgende stukje tekst op basis van wat het geleerd heeft",
                "Het voert de code uit die je vraagt",
                "Het begrijpt de wereld zoals een mens",
            ],
            1,
            "Een taalmodel voorspelt token na token. Daarom kan het overtuigend klinken en toch fout zijn.",
        ),
        keuze(
            "Wat is een **hallucinatie** van een AI-model?",
            [
                "Een fout in de hardware",
                "Een antwoord dat overtuigend klinkt maar niet klopt",
                "Een afbeelding die het model tekent",
                "Een antwoord dat te lang is",
            ],
            1,
            "Daarom moet je wat een AI zegt (en de code die het schrijft) altijd controleren.",
        ),
    ],
}
