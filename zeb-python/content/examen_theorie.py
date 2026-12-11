from helpers import les, voorspel, keuze, kort

VORIG = "Vorig examen, deel A, vraag "

NIVEAU = {
    "key": "examen-a",
    "titel": "Oefenexamen: theorie (deel A)",
    "kort": "een echt examen van vorig jaar",
    "hoofdstuk": "vorig examen · hoorcolleges",
    "spiek": [],
    "doel": "Je kan de twaalf gesloten theorievragen van een vorig examen beantwoorden, en je kent de begrippen die erbij horen.",
    "uitleg": [
        les(
            "Zo ziet deel A eruit",
            """
            *Uit een vorig examen.* Deel A bestaat uit twaalf korte vragen. Het antwoord is
            telkens **een getal of één begrip**:
            - vier **omzettingen** tussen decimaal, binair en hexadecimaal;
            - een begrip over de **computer** (welk geheugen?);
            - een begrip uit **Python** (bestanden: pickle);
            - twee **rekenvragen**: hoe lang duurt het kraken van een paswoord, en hoe
              groot is een kans bij een hash;
            - vier **begrippen** over beveiliging, softwareontwikkeling en regels.

            De begrippen van de laatste vier vragen staan niet in de leerstof die we
            hadden. De kaarten hieronder leggen ze uit. Vraag Zeb of de prof ze in de
            hoorcolleges behandeld heeft, want er kunnen er nog meer van dat soort zijn.
            """,
        ),
        les(
            "Omzetten: de snelle weg",
            """
            *Herhaling van het niveau "Bits, bytes en codering".*
            - **Hex → binair**: elk hexcijfer wordt precies **4 bits**. `D` = 13 = `1101`
              en `9` = `1001`, dus `D9` = `1101 1001`. Binair → hex gaat omgekeerd: knip
              in groepjes van 4 vanaf rechts.
            - **Hex → decimaal**: de plaatsen zijn 1, 16, 256, 4096. `3A7` = 3 × 256 +
              10 × 16 + 7 = 935.
            - **Decimaal → binair**: trek telkens de grootste macht van 2 af die past
              (128, 64, 32, 16, 8, 4, 2, 1). 209 = 128 + 64 + 16 + 1, dus `1101 0001`.
            - **Binair → decimaal**: tel de machten van 2 op waar een 1 staat.
              `10001101` = 128 + 8 + 4 + 1 = 141.

            Schrijf op papier altijd je tussenstappen: zo vind je je fout snel terug.
            In Python kan je je antwoord nakijken:
            """,
            """
            print(int("3A7", 16))
            print(format(0xD9, "b"))
            print(format(209, "b"))
            print(int("10001101", 2))
            """,
        ),
        les(
            "Cachegeheugen",
            """
            *Niet uit het boek: algemene kennis.* Geheugen is een afweging tussen
            **snel** en **groot**. Van snel en klein naar traag en groot:
            - **registers** in de processor (een handvol waarden);
            - **cache**: klein en zeer snel geheugen **in of naast de processor**
              (niveaus L1, L2 en L3). Het bewaart een kopie van de gegevens en instructies
              die de processor vaak gebruikt, zodat hij niet telkens naar het tragere
              werkgeheugen moet;
            - **werkgeheugen (RAM)**: groter, trager, vluchtig;
            - **opslag (SSD, harde schijf)**: heel groot, het traagst, blijvend.

            Herken de vraag: "klein, zeer snel, vaak gebruikte gegevens, sneller dan het
            hoofdgeheugen" is altijd **cache**.
            """,
        ),
        les(
            "Pickle: data in één keer bewaren",
            """
            *Uit labo 6.* Met de module `pickle` schrijf je een hele datastructuur (een
            list, een dictionary, ...) met **één instructie** naar een bestand, en lees je
            ze met één instructie terug:
            - wegschrijven: open het bestand met `"wb"` (write binary) en gebruik
              `pickle.dump(data, bestand)`;
            - inlezen: open met `"rb"` (read binary) en gebruik
              `data = pickle.load(bestand)`.

            Dat proces heet **pickling** (of **serialiseren**): de datastructuur wordt
            omgezet naar een rij bytes. Het bestand is **binair**: in Kladblok of WordPad
            zie je er alleen rommel in. Wil je een bestand dat je kan lezen, dan schrijf je
            zelf tekst met `write`.
            """,
        ),
        les(
            "Rekenen: hoe lang duurt kraken?",
            """
            *Uit een vorig examen; zie ook "Hoe sterk is een paswoord?".* Een alfabet van
            **62 tekens** is 26 kleine letters + 26 hoofdletters + 10 cijfers. Een
            paswoord van n tekens heeft **62ⁿ** mogelijkheden.

            Redeneer met **verhoudingen**, dan moet je geen grote getallen uitrekenen:
            - **2 tekens langer**: 62² = 3844 keer meer mogelijkheden, dus 3844 keer langer;
            - een computer die **1000 keer sneller** is, heeft 1000 keer minder tijd nodig.

            Duurde het eerst 1 minuut, dan nu 1 × 3844 ÷ 1000 = 3,844 minuten. Naar
            beneden afgerond op een halve minuut: **3,5 minuten**.
            """,
            """
            tijd = 1
            tijd = tijd * 62 ** 2
            tijd = tijd / 1000
            print(tijd, "minuten")
            print(int(tijd * 2) / 2, "minuten (afgerond op een halve minuut)")
            """,
        ),
        les(
            "Rekenen: kansen bij een hash",
            """
            *Uit een vorig examen; zie ook "Paswoorden bewaren: hashing".* Een goede
            hashfunctie geeft bits die er willekeurig uitzien: elke bit is 0 met kans
            **½**, los van de andere bits. Dan is de kans dat de eerste n bits **allemaal 0**
            zijn: ½ × ½ × ... = **(½)ⁿ = 1 / 2ⁿ**.

            **Bitcoin-mining** werkt zo: probeer heel veel invoer tot de hash met genoeg
            nullen begint. Hoe meer nullen gevraagd worden, hoe moeilijker: gemiddeld heb
            je 2ⁿ pogingen nodig. Voor 93 nulbits is de kans 1 / 2⁹³, ongeveer 10⁻²⁸.
            """,
            """
            n = 93
            print(2 ** n)
            print(1 / 2 ** n)
            """,
        ),
        les(
            "Beveiliging: firewall en defense in depth",
            """
            *Niet uit het boek: algemene kennis.*
            - **Firewall**: controleert het netwerkverkeer en **blokkeert** verbindingen
              die niet voldoen aan vooraf ingestelde **regels**.
            - **Defense in depth** (gelaagde beveiliging): je zet **meerdere, overlappende
              lagen** beveiliging in. Faalt er één, dan houdt de volgende de aanval nog
              tegen. Voorbeelden van lagen: firewall, antivirus, updates, sterke paswoorden
              met **tweestapsverificatie**, back-ups, opleiding van gebruikers.

            Andere begrippen die vaak terugkomen:
            - **phishing**: een valse mail of website die je gegevens probeert te stelen;
            - **malware**: kwaadaardige software, zoals een virus of **ransomware**
              (versleutelt je bestanden en vraagt losgeld);
            - **encryptie**: gegevens versleutelen zodat alleen wie de sleutel heeft ze
              kan lezen.
            """,
        ),
        les(
            "Wie doet wat in een softwareproject?",
            """
            *Niet uit het boek: algemene kennis.*
            - **Software-analist**: zoekt uit wat de klant nodig heeft en legt de **eisen**
              vast.
              - **Functionele eisen**: *wat* het systeem moet doen (een bestelling
                plaatsen, een rapport maken).
              - **Niet-functionele eisen**: *hoe goed* het dat moet doen (snelheid,
                veiligheid, gebruiksgemak, betrouwbaarheid).
            - **Software-architect**: bepaalt en bewaakt de **structuur** en de
              **technische keuzes** van het systeem, zodat het aan die eisen voldoet.
            - **Ontwikkelaar** (programmeur): schrijft de code.
            - **Tester**: controleert of de software werkt zoals gevraagd.
            """,
        ),
        les(
            "Markeringen en regels",
            """
            *Niet uit het boek: algemene kennis.*
            - **CE-markering**: het product voldoet aan de **Europese** eisen voor
              veiligheid, gezondheid en milieu, en mag vrij verhandeld worden binnen de EU.
            - **Doorgekruiste vuilnisbak**: elektronica hoort niet bij het gewone afval,
              maar moet apart ingezameld en gerecycleerd worden.
            - **GDPR** (in het Nederlands **AVG**): de Europese privacywet die regelt hoe
              bedrijven persoonsgegevens mogen verzamelen en bewaren.
            """,
        ),
    ],
    "oefeningen": [
        kort("Zet het hexadecimale getal **3A7** om naar decimaal.", [int("3A7", 16)],
             "3 × 256 + 10 × 16 + 7 × 1 = 768 + 160 + 7 = 935.", boek=VORIG + "1"),
        kort("Zet het hexadecimale getal **D9** om naar binair.", [format(0xD9, "b"), "0b11011001"],
             "Elk hexcijfer wordt 4 bits: D = 13 = 1101 en 9 = 1001. Samen: 1101 1001.", boek=VORIG + "2"),
        kort("Zet het decimale getal **209** om naar binair.", [format(209, "b"), "0b11010001"],
             "209 = 128 + 64 + 16 + 1. Zet een 1 op die plaatsen: 1101 0001.", boek=VORIG + "3"),
        kort("Zet het binaire getal **10001101** om naar decimaal.", [int("10001101", 2)],
             "128 + 8 + 4 + 1 = 141.", boek=VORIG + "4"),
        kort(
            """
            Welk computergeheugen is klein en zeer snel, en slaat vaak gebruikte gegevens en instructies
            tijdelijk op zodat de processor er sneller toegang toe heeft dan vanuit het hoofdgeheugen?
            """,
            ["cache", "cachegeheugen", "cache-geheugen", "cache geheugen", "het cachegeheugen", "cache memory"],
            "Het **cachegeheugen** zit in of vlak bij de processor. Het werkgeheugen (RAM) is groter maar trager.",
            boek=VORIG + "5",
        ),
        kort(
            """
            Hoe noemt het proces waarbij je in Python met één instructie complexere datastructuren kan
            inlezen of wegschrijven van of naar een bestand, maar waarbij je de weggeschreven data niet
            meer kan lezen in Kladblok of WordPad?
            """,
            ["pickling", "pickle", "picklen", "pickelen", "het picklen", "serialiseren", "serialisatie",
             "serialization", "serializatie"],
            "**Pickling** (serialiseren) met de module `pickle`: `pickle.dump` en `pickle.load`, met een binair bestand (`\"wb\"` en `\"rb\"`).",
            boek=VORIG + "6",
        ),
        kort(
            """
            Het kraken van een paswoord van 6 willekeurige tekens uit een alfabet van 62 tekens duurt op een
            pc gemiddeld 1 minuut. Hoe lang duurt het kraken van een paswoord dat **twee tekens langer** is,
            op een cloudserver die **1000 keer sneller** rekent? Geef je antwoord in minuten, naar beneden
            afgerond op een halve minuut.
            """,
            ["3,5", "3.5", "3,5 minuten", "3,5 min", "3 minuten 30 seconden", "3 min 30", "210 seconden"],
            "2 tekens langer: 62² = 3844 keer meer mogelijkheden. 1000 keer sneller: delen door 1000. 1 × 3844 ÷ 1000 = 3,844 minuten, afgerond naar beneden op een halve minuut: **3,5 minuten**.",
            boek=VORIG + "7",
        ),
        kort(
            """
            Een hash (zoals SHA-256) heeft 256 bits. Wat is de kans dat de **eerste 93 bits** allemaal 0 zijn
            bij de hash van een willekeurige invoer? Schrijf je antwoord als `1/2^...`.
            """,
            ["1/2^93", "2^-93", "2^(-93)", "(1/2)^93", "0,5^93", "1/2**93", "2**-93", "2**(-93)", "(1/2)**93",
             "0.5**93", "2⁻⁹³", "1/2⁹³", "(½)^93", "½^93"],
            "Elke bit is 0 met kans ½, onafhankelijk van de andere. Voor 93 bits: (½)⁹³ = 1 / 2⁹³, ongeveer 10⁻²⁸.",
            boek=VORIG + "8",
        ),
        kort(
            """
            Hoe noemt men de beveiligingsstrategie waarbij meerdere, overlappende beveiligingslagen worden
            ingezet, zodat het falen van één maatregel niet meteen tot een geslaagde aanval leidt?
            """,
            ["defense in depth", "defence in depth", "gelaagde beveiliging", "gelaagde verdediging",
             "diepteverdediging", "verdediging in de diepte", "layered security"],
            "**Defense in depth** (gelaagde beveiliging): firewall, antivirus, updates, tweestapsverificatie, back-ups, ... Faalt er één laag, dan is er nog een volgende.",
            boek=VORIG + "9",
        ),
        kort(
            """
            Hoe noemt men de persoon die de structuur en de technische keuzes van een softwaresysteem
            bewaakt, zodat het voldoet aan de functionele en niet-functionele eisen die de software-analist
            heeft vastgelegd?
            """,
            ["software architect", "softwarearchitect", "software-architect", "architect", "de architect",
             "de software architect", "de softwarearchitect", "systeemarchitect"],
            "De **software-architect**. De analist legt vast *wat* nodig is, de architect bepaalt *hoe* het systeem gebouwd wordt.",
            boek=VORIG + "10",
        ),
        kort(
            """
            Hoe noemt men het beveiligingssysteem dat het netwerkverkeer controleert en ongewenste of
            gevaarlijke verbindingen blokkeert op basis van vooraf ingestelde regels?
            """,
            ["firewall", "een firewall", "de firewall"],
            "Een **firewall**. Een antivirusprogramma kijkt naar bestanden en programma's, een firewall naar netwerkverkeer.",
            boek=VORIG + "11",
        ),
        kort(
            """
            Welke markering op een product geeft aan dat het voldoet aan de Europese veiligheids-,
            gezondheids- en milieueisen en vrij binnen de EU mag worden verhandeld?
            """,
            ["CE", "CE-markering", "CE markering", "de CE-markering", "CE-label", "CE-logo", "CE-teken",
             "CE-keurmerk", "CE-merk"],
            "De **CE-markering** (Conformité Européenne).",
            boek=VORIG + "12",
        ),
        # Extra oefening in dezelfde stijl
        kort("Zet het hexadecimale getal **B7** om naar binair.", [format(0xB7, "b"), "0b10110111"],
             "B = 11 = 1011 en 7 = 0111. Samen: 1011 0111. Vergeet de 0 vooraan bij 0111 niet!"),
        kort("Zet het hexadecimale getal **2BC** om naar decimaal.", [int("2BC", 16)],
             "2 × 256 + 11 × 16 + 12 = 512 + 176 + 12 = 700."),
        kort("Zet het decimale getal **157** om naar binair.", [format(157, "b"), "0b10011101"],
             "157 = 128 + 16 + 8 + 4 + 1, dus 1001 1101."),
        kort("Zet het binaire getal **11100110** om naar decimaal.", [int("11100110", 2)],
             "128 + 64 + 32 + 4 + 2 = 230."),
        kort("Zet het binaire getal **1011 1110** om naar hexadecimaal.", [format(0b10111110, "X"), "0xBE"],
             "Groepjes van 4: 1011 = 11 = B en 1110 = 14 = E. Samen: BE."),
        kort(
            """
            Een paswoord van 4 kleine letters (26 tekens) kraak je in gemiddeld 2 seconden. Hoeveel seconden
            duurt een paswoord van **6** kleine letters op een computer die **10 keer sneller** is? Rond af op
            een geheel getal.
            """,
            [round(2 * 26 ** 2 / 10)],
            "2 tekens langer: 26² = 676 keer langer. 10 keer sneller: delen door 10. 2 × 676 ÷ 10 = 135,2, afgerond 135 seconden.",
        ),
        kort(
            """
            Een pincode van 4 cijfers raad je met brute force in gemiddeld 5 seconden. Hoeveel seconden duurt
            een pincode van **6** cijfers op dezelfde computer?
            """,
            [5 * 10 ** 2],
            "2 cijfers meer: 10² = 100 keer meer mogelijkheden, dus 5 × 100 = 500 seconden.",
        ),
        kort(
            "Wat is de kans dat de eerste **10 bits** van een hash allemaal 0 zijn? Schrijf als `1/...`.",
            ["1/1024", "1/2^10", "2^-10", "(1/2)^10", "1/2**10"],
            "(½)¹⁰ = 1 / 2¹⁰ = 1 / 1024.",
        ),
        kort(
            "Hoeveel pogingen heb je **gemiddeld** nodig om een hash te vinden waarvan de eerste **20 bits** 0 zijn? Schrijf als `2^...`.",
            ["2^20", "2**20", str(2 ** 20), "1048576"],
            "De kans per poging is 1 / 2²⁰, dus gemiddeld 2²⁰ (ongeveer een miljoen) pogingen.",
        ),
        keuze(
            "Zet deze geheugens van **snel en klein** naar **traag en groot**.",
            ["RAM, cache, SSD", "cache, RAM, SSD", "SSD, RAM, cache", "cache, SSD, RAM"],
            1,
            "Cache in de processor, dan het werkgeheugen (RAM), dan de opslag (SSD of harde schijf).",
        ),
        keuze(
            "Welke regels horen bij **pickle**?",
            [
                "`open(\"data.pkl\", \"w\")` en `bestand.write(data)`",
                "`open(\"data.pkl\", \"wb\")` en `pickle.dump(data, bestand)`",
                "`open(\"data.pkl\", \"r\")` en `pickle.dump(bestand)`",
                "`open(\"data.pkl\", \"rb\")` en `pickle.write(data)`",
            ],
            1,
            "Pickle schrijft bytes, dus het bestand opent in binaire modus: `\"wb\"` om te schrijven, `\"rb\"` om te lezen met `pickle.load(bestand)`.",
            code="""
            import pickle
            scores = {"Zeb": 17, "Lien": 15}
            with open("scores.pkl", "wb") as bestand:
                pickle.dump(scores, bestand)
            with open("scores.pkl", "rb") as bestand:
                terug = pickle.load(bestand)
            print(terug["Zeb"])
            """,
            draai=False,
            boek="Labo 6",
        ),
        keuze(
            "Wat is het verschil tussen een **firewall** en een **antivirusprogramma**?",
            [
                "Er is geen verschil",
                "Een firewall controleert het netwerkverkeer, een antivirusprogramma zoekt kwaadaardige bestanden en programma's",
                "Een firewall verwijdert virussen, een antivirusprogramma blokkeert verbindingen",
                "Een firewall versleutelt je bestanden",
            ],
            1,
            "Samen zijn het twee lagen van **defense in depth**.",
        ),
        keuze(
            "Welke van deze eisen is een **niet-functionele** eis?",
            [
                "De gebruiker kan een factuur afdrukken",
                "De website toont binnen 2 seconden het resultaat",
                "De klant kan een bestelling annuleren",
                "De app berekent het gemiddelde van de punten",
            ],
            1,
            "Functionele eisen zeggen *wat* het systeem doet. Niet-functionele eisen zeggen *hoe goed*: snelheid, veiligheid, gebruiksgemak.",
        ),
        keuze(
            "Wie legt in een softwareproject vast **wat** de klant nodig heeft?",
            ["De software-analist", "De software-architect", "De tester", "De firewall"],
            0,
            "De analist legt de eisen vast; de architect bewaakt de structuur en technische keuzes zodat het systeem eraan voldoet.",
        ),
        keuze(
            "Je krijgt een mail van \"je bank\" met een link om dringend je paswoord in te geven. Hoe heet dit?",
            ["Ransomware", "Phishing", "Een firewall", "Encryptie"],
            1,
            "**Phishing**: met een valse mail of website je gegevens stelen. Geen enkele bank vraagt je paswoord via mail.",
        ),
    ],
}
