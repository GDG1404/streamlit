from helpers import les, voorspel, keuze, kort

TEKST = {"data.txt": "Python op papier\n"}

NIVEAU = {
    "key": "theorie-systeem",
    "titel": "Theorie: computer, audio, beeld en bestanden",
    "kort": "componenten, sampling, pixels, bestanden",
    "hoofdstuk": "hoorcollege 3, 8 en 9 · boek 15, 16, 18",
    "spiek": ["files"],
    "doel": "Je kent de onderdelen van een computer, en je kan uitrekenen hoeveel geheugen geluid en beelden innemen. Je weet hoe bestanden opgeslagen en gelezen worden.",
    "uitleg": [
        les(
            "De onderdelen van een computer",
            """
            *Niet uit het boek; vergelijk met je notities van hoorcollege 3.*
            - **Processor (CPU)**: voert de instructies van programma's uit, heel snel na
              elkaar (miljarden per seconde, de kloksnelheid in GHz). Moderne processoren
              hebben meerdere **kernen** die tegelijk werken.
            - **Werkgeheugen (RAM)**: snel geheugen voor de programma's en gegevens die
              nu gebruikt worden. Het is **vluchtig**: als de stroom uitvalt, is het leeg.
            - **Opslag (SSD of harde schijf)**: bewaart bestanden **blijvend**, ook zonder
              stroom, maar is trager dan RAM.
            - **Moederbord en bus**: verbinden alle onderdelen.
            - **Invoer en uitvoer (I/O)**: toetsenbord, scherm, netwerk, ...

            Het **besturingssysteem** (cursus 15.1) beheert al die onderdelen, de
            bestanden en de programma's die draaien.
            """,
        ),
        les(
            "Geluid digitaliseren: sampling",
            """
            *Niet uit het boek; vergelijk met je notities van hoorcollege 8.*
            Geluid is een golf. Om het op te slaan, **meet** je die golf heel vaak:
            - **samplefrequentie**: hoeveel metingen per seconde, in hertz (Hz). Een cd
              gebruikt 44 100 Hz.
            - **bitdiepte**: hoeveel bits per meting. Een cd gebruikt 16 bits, dus
              2¹⁶ = 65 536 mogelijke niveaus.
            - **kanalen**: 1 voor mono, 2 voor stereo.

            **Grootte in bytes** = samplefrequentie × bitdiepte × kanalen × seconden ÷ 8.

            **Nyquist:** de samplefrequentie moet minstens **twee keer** zo hoog zijn als
            de hoogste frequentie die je wil opnemen. Mensen horen tot ongeveer 20 kHz,
            daarom kiest een cd 44,1 kHz.
            """,
            """
            frequentie = 44100
            bitdiepte = 16
            kanalen = 2
            seconden = 60
            grootte = frequentie * bitdiepte * kanalen * seconden // 8
            print(grootte, "bytes")
            print(round(grootte / 1_000_000, 1), "MB")
            """,
        ),
        les(
            "Digitale beelden",
            """
            *Niet uit het boek; vergelijk met je notities van hoorcollege 9.*
            Een digitale afbeelding is een **matrix van pixels**: breedte × hoogte.
            - **grijswaarden**: 1 byte per pixel, van 0 (zwart) tot 255 (wit)
            - **kleur (RGB)**: 3 bytes per pixel, één voor **rood**, **groen** en
              **blauw**, elk van 0 tot 255. Dat geeft 256³ ≈ 16,7 miljoen kleuren.
              (255, 0, 0) is rood, (0, 0, 0) zwart, (255, 255, 255) wit.

            **Grootte zonder compressie** = breedte × hoogte × bytes per pixel.
            Een foto van 1920 × 1080 in kleur is dus 1920 · 1080 · 3 = 6 220 800 bytes.
            """,
            """
            breedte = 1920
            hoogte = 1080
            print(breedte * hoogte * 3, "bytes in kleur")
            print(breedte * hoogte, "bytes in grijswaarden")
            """,
        ),
        les(
            "Bestanden",
            """
            *Uit het boek, 16.1 en 18.1.*
            - Een **tekstbestand** bevat tekens, opgeslagen volgens een codering (zoals
              UTF-8). Een **binair bestand** bevat gewoon bytes: afbeeldingen, geluid,
              programma's. Die open je met mode `"rb"` of `"wb"`.
            - `open()` geeft een **handle** (bijvoorbeeld `fp`) waarmee je het bestand gebruikt.
            - Het bestand heeft een **pointer**: de positie waar je nu leest of schrijft.
              Elke `read()` schuift de pointer op.
            - Lezen en schrijven gebeurt via een **buffer**: een stuk geheugen dat in
              blokken naar de schijf gaat. Daarom moet je een bestand **sluiten**
              (`close()`), anders staat wat je schreef misschien nog niet op de schijf.
            """,
            """
            fp = open("data.txt")
            print(fp.read(6))
            print(fp.read(3))
            fp.close()
            """,
            bestanden=TEKST,
        ),
    ],
    "oefeningen": [
        keuze(
            "Welk geheugen is **leeg** nadat je de computer uitzet?",
            ["De SSD", "De harde schijf", "Het werkgeheugen (RAM)", "Een USB-stick"],
            2,
            "RAM is vluchtig: zonder stroom verdwijnt de inhoud. Opslag zoals een SSD bewaart gegevens blijvend.",
        ),
        keuze(
            "Wat doet de **processor (CPU)**?",
            ["Hij bewaart bestanden blijvend", "Hij voert de instructies van programma's uit",
             "Hij toont beelden op het scherm", "Hij verbindt de computer met het internet"],
            1,
            "De CPU voert instructie na instructie uit. Opslag bewaart, I/O-apparaten tonen en communiceren.",
        ),
        keuze(
            "Waarom worden programma's eerst in het **RAM** geladen in plaats van rechtstreeks van de SSD uitgevoerd?",
            ["RAM is goedkoper", "RAM is veel sneller", "RAM bewaart gegevens blijvend", "De SSD kan geen programma's bevatten"],
            1,
            "RAM is veel sneller dan opslag, maar vluchtig en duurder. Daarom: bewaren op de SSD, uitvoeren vanuit het RAM.",
        ),
        kort("Hoeveel verschillende niveaus kan één sample van **16 bits** aannemen?", [2 ** 16],
             "2¹⁶ = 65 536."),
        kort("Hoeveel bytes neemt **1 seconde** cd-audio in? (44 100 Hz, 16 bits, stereo)", [44100 * 16 * 2 // 8],
             "44 100 × 16 × 2 ÷ 8 = 176 400 bytes per seconde.",
             code="""
             print(44100 * 16 * 2 * 1 // 8)
             """,
             draai=False),
        kort("Hoeveel bytes neemt **10 seconden** mono-audio in, met 8000 Hz en 8 bits per sample?", [8000 * 8 * 1 * 10 // 8],
             "8000 × 8 × 1 × 10 ÷ 8 = 80 000 bytes."),
        keuze(
            "Je wil geluid opnemen met frequenties tot **10 kHz**. Wat is de laagste samplefrequentie die volstaat?",
            ["5 kHz", "10 kHz", "20 kHz", "44,1 kHz"],
            2,
            "Volgens Nyquist moet je minstens twee keer de hoogste frequentie samplen: 2 × 10 kHz = 20 kHz.",
        ),
        keuze(
            "Wat gebeurt er als je de **bitdiepte** van een opname verhoogt?",
            ["Je kan hogere tonen opnemen", "De metingen zijn nauwkeuriger en het bestand wordt groter",
             "Het bestand wordt kleiner", "Het geluid wordt luider"],
            1,
            "Meer bits per meting betekent meer mogelijke niveaus, dus een nauwkeuriger geluid, maar ook meer bytes. Hogere tonen vragen een hogere samplefrequentie.",
        ),
        kort("Hoeveel bytes neemt een **kleurenafbeelding** (RGB) van 100 × 50 pixels in, zonder compressie?", [100 * 50 * 3],
             "100 × 50 pixels × 3 bytes = 15 000 bytes."),
        kort("Hoeveel bytes neemt een afbeelding in **grijswaarden** van 640 × 480 pixels in, zonder compressie?", [640 * 480],
             "640 × 480 × 1 byte = 307 200 bytes."),
        keuze(
            "Welke kleur is de pixel **(255, 255, 0)** in RGB?",
            ["Rood", "Geel", "Wit", "Cyaan"],
            1,
            "Rood en groen volledig, geen blauw: dat mengt tot geel. (255, 255, 255) is wit, (0, 255, 255) is cyaan.",
        ),
        kort("Hoeveel verschillende kleuren kan je maken met **3 bytes** per pixel?", [256 ** 3],
             "256 × 256 × 256 = 16 777 216, ongeveer 16,7 miljoen."),
        voorspel(
            """
            fp = open("data.txt")
            print(fp.read(6))
            print(fp.read(3))
            fp.close()
            """,
            "Elke `read()` begint waar de pointer staat. De eerste leest `Python`, de tweede de volgende 3 tekens: spatie, o en p.",
            bestanden=TEKST,
            boek="16.1",
        ),
        keuze(
            "Waarom moet je een bestand waarin je geschreven hebt **sluiten** met `close()`?",
            [
                "Anders kan je het bestand nooit meer openen",
                "Zodat de buffer naar de schijf geschreven wordt en het bestand vrijkomt",
                "Om het bestand te comprimeren",
                "Dat hoeft niet: Python sluit nooit bestanden",
            ],
            1,
            "Wat je schrijft, komt eerst in een buffer. Pas bij `close()` (of `flush()`) staat het zeker op de schijf.",
            boek="16.1",
        ),
        keuze(
            "Welk van deze bestanden is een **binair** bestand?",
            ["Een Python-programma (.py)", "Een tekstbestand (.txt)", "Een foto (.jpg)", "Een CSV-bestand (.csv)"],
            2,
            "Een foto bestaat uit bytes die geen tekst voorstellen. De andere drie bevatten leesbare tekst.",
            boek="18",
        ),
    ],
}
