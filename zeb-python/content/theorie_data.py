from helpers import les, voorspel, keuze, kort

NIVEAU = {
    "key": "theorie-data",
    "titel": "Theorie: bits, bytes en codering",
    "kort": "binair, hexadecimaal, ASCII, UTF-8",
    "hoofdstuk": "hoorcollege 6 en 9 · boek 10.7, 19",
    "spiek": ["base-types", "conversions"],
    "doel": "Je kan rekenen met bits en bytes, getallen omzetten tussen decimaal, binair en hexadecimaal, en je weet hoe ASCII en UTF-8 tekens opslaan.",
    "uitleg": [
        les(
            "Bits en bytes",
            """
            *Uit het boek, 19.1.* Een **bit** is de kleinste eenheid: 0 of 1. Een
            **byte** is een groep van **8 bits**.
            - met n bits kan je **2ⁿ** verschillende waarden maken
            - een byte heeft dus 2⁸ = **256** waarden: van 0 tot en met 255

            Grotere eenheden: kilobyte (KB), megabyte (MB), gigabyte (GB). Let op:
            soms is 1 KB = 1000 bytes, soms 1024 bytes (dat heet dan eigenlijk een
            *kibibyte*, KiB). Kijk in je notities welke afspraak de prof gebruikt.
            """,
            """
            print(2 ** 8)
            print(2 ** 16)
            print(2 ** 10)
            """,
        ),
        les(
            "Binair tellen",
            """
            *Uit het boek, 19.1.1.* In een binair getal is elke positie een macht van 2.
            De meest rechtse bit is 2⁰ = 1, de volgende 2¹ = 2, dan 4, 8, 16, 32, 64, 128.

            **Binair → decimaal:** tel de waarden op waar een 1 staat.
            11010010 = 128 + 64 + 16 + 2 = **210**.

            **Decimaal → binair:** deel telkens door 2 en noteer de rest. De resten,
            van **onder naar boven** gelezen, vormen het binaire getal.
            13: 13 ÷ 2 = 6 rest 1, 6 ÷ 2 = 3 rest 0, 3 ÷ 2 = 1 rest 1, 1 ÷ 2 = 0 rest 1
            → **1101**.

            In Python: `int("11010010", 2)` en `bin(13)`.
            """,
            """
            print(int("11010010", 2))
            print(bin(13))
            """,
        ),
        les(
            "Hexadecimaal",
            """
            *Uit het boek, 10.7 en 19.1.* Hexadecimaal is **talstelsel 16**: de cijfers
            zijn 0 tot 9 en daarna A (10), B (11), C (12), D (13), E (14), F (15).
            In Python schrijf je een hexadecimaal getal met `0x` ervoor: `0x2F`.

            **Hex → decimaal:** elke positie is een macht van 16.
            2F = 2 · 16 + 15 = **47**. 1A3 = 1 · 256 + 10 · 16 + 3 = **419**.

            **Decimaal → hex:** deel telkens door 16 en noteer de rest (als hex-cijfer),
            van onder naar boven gelezen. 200 ÷ 16 = 12 rest 8 → **C8**.
            255 ÷ 16 = 15 rest 15 → **FF**.

            **Binair ↔ hex:** één hex-cijfer is precies **4 bits**. Een byte is dus twee
            hex-cijfers: 1101 0010 → D en 2 → **D2**.
            """,
            """
            print(int("2F", 16), int("1A3", 16))
            print(hex(200), hex(255))
            print(hex(0b11010010))
            """,
        ),
        les(
            "ASCII",
            """
            *Uit het boek, 10.7.1.* **ASCII** is de basiscodering van tekens: een
            **7-bits** code voor **128** tekens. Elk teken heeft een nummer:
            - de spatie is 32, `"0"` is 48, `"A"` is 65 (hex 41), `"a"` is 97 (hex 61)
            - cijfers komen vóór hoofdletters, en hoofdletters vóór kleine letters
            - de nummers 0 tot 31 (en 127) zijn controletekens, zoals de nieuwe regel

            In Python: `ord("A")` geeft 65, `chr(65)` geeft `"A"`.
            """,
            """
            print(ord("A"), ord("a"), ord("0"))
            print(chr(65 + 2), hex(ord("a")))
            print("mango" > "mangaan")
            """,
        ),
        les(
            "UTF-8",
            """
            *Uit het boek, 10.7 en 19.1.2.* **Unicode** kent een nummer toe aan alle tekens
            van alle talen. **UTF-8** is de manier om die op te slaan in bytes:
            - een ASCII-teken neemt **1 byte**; die byte begint met een **0**
            - andere tekens nemen **2 tot 4 bytes**. De eerste byte (de *leidende byte*)
              begint met evenveel enen als er bytes zijn: `110xxxxx` voor 2 bytes,
              `1110xxxx` voor 3, `11110xxx` voor 4
            - elke volgende byte begint met **10**

            Zo is `é` 2 bytes, `€` 3 bytes en een emoji 4 bytes. Een tekst in UTF-8 die
            alleen ASCII bevat, is dus gewoon ASCII.
            """,
            """
            for teken in ["A", "é", "€"]:
                print(teken, len(teken.encode("utf-8")), teken.encode("utf-8"))
            """,
        ),
        les(
            "Rekenen met bits",
            """
            *Uit het boek, 19.2.* Bitsgewijze operatoren werken op elke bit apart:
            - `a & b` (en): 1 als **beide** bits 1 zijn
            - `a | b` (of): 1 als **minstens één** bit 1 is
            - `a ^ b` (xor): 1 als de bits **verschillen**
            - `a << n` schuift n plaatsen naar links: dat is maal 2ⁿ
            - `a >> n` schuift n plaatsen naar rechts: dat is gedeeld door 2ⁿ (afgerond naar beneden)

            Voorbeeld: 1100 & 1010 = 1000, 1100 | 1010 = 1110.
            """,
            """
            a = 0b1100
            b = 0b1010
            print(a & b, a | b, a ^ b)
            print(bin(a & b), bin(a | b))
            print(5 << 1, 20 >> 2)
            """,
        ),
    ],
    "oefeningen": [
        kort("Hoeveel verschillende waarden kan je voorstellen met **één byte**?", [2 ** 8],
             "Een byte heeft 8 bits, dus 2⁸ = 256 waarden (0 tot en met 255)."),
        kort("Hoeveel verschillende waarden kan je voorstellen met **12 bits**?", [2 ** 12],
             "Met n bits heb je 2ⁿ mogelijkheden: 2¹² = 4096."),
        kort("Zet het binaire getal **1011** om naar decimaal.", [int("1011", 2)],
             "8 + 0 + 2 + 1 = 11."),
        kort("Zet het binaire getal **11010010** om naar decimaal.", [int("11010010", 2)],
             "128 + 64 + 16 + 2 = 210. Dit is het voorbeeld uit het boek (19.1.1).",
             boek="19.1.1"),
        kort("Zet **13** om naar binair.", [bin(13)[2:], "0b1101", "00001101"],
             "13 = 8 + 4 + 1, dus 1101. Of: telkens delen door 2 en de resten van onder naar boven lezen."),
        kort("Zet **100** om naar binair.", [bin(100)[2:], "0b1100100", "01100100"],
             "100 = 64 + 32 + 4, dus 1100100."),
        kort("Zet het hexadecimale getal **2F** om naar decimaal.", [int("2F", 16)],
             "2 · 16 + 15 = 47. F staat voor 15."),
        kort("Zet het hexadecimale getal **1A3** om naar decimaal.", [int("1A3", 16)],
             "1 · 256 + 10 · 16 + 3 = 256 + 160 + 3 = 419. A staat voor 10."),
        kort("Zet **255** om naar hexadecimaal.", [format(255, "X")],
             "255 ÷ 16 = 15 rest 15. 15 is F, dus FF. Dat is ook de grootste waarde van één byte."),
        kort("Zet **200** om naar hexadecimaal.", [format(200, "X")],
             "200 ÷ 16 = 12 rest 8. 12 is C, dus C8."),
        kort("Zet het binaire getal **1101 0010** om naar hexadecimaal.", [format(0b11010010, "X")],
             "Elke groep van 4 bits is één hex-cijfer: 1101 = 13 = D en 0010 = 2. Dus D2."),
        keuze(
            "Hoeveel bits stelt **één hexadecimaal cijfer** voor?",
            ["2", "4", "8", "16"],
            1,
            "16 = 2⁴, dus één hex-cijfer is 4 bits. Een byte (8 bits) is twee hex-cijfers.",
        ),
        keuze(
            "Hoeveel tekens heeft de standaard **ASCII**-tabel?",
            ["64", "128", "256", "Meer dan een miljoen"],
            1,
            "ASCII is een 7-bits code: 2⁷ = 128 tekens. Meer dan een miljoen is Unicode.",
            boek="10.7",
        ),
        voorspel(
            """
            print(ord("C"), chr(97 + 2))
            print(hex(ord("A")))
            print("Zeb" < "an")
            """,
            """
            `"C"` is 67. 97 is `"a"`, plus 2 is `"c"`. `"A"` is 65 = 0x41. Hoofdletters hebben
            kleinere nummers dan kleine letters, dus `"Zeb" < "an"` is True.
            """,
        ),
        keuze(
            "Hoeveel bytes gebruikt **UTF-8** voor de tekens `A`, `é` en `€`?",
            ["1, 1 en 1", "1, 2 en 3", "2, 2 en 2", "1, 2 en 4"],
            1,
            "ASCII-tekens nemen 1 byte, andere tekens 2 tot 4 bytes: `é` neemt er 2, `€` 3.",
            code="""
            for t in ["A", "é", "€"]:
                print(len(t.encode("utf-8")))
            """,
            boek="19.1.2",
        ),
        keuze(
            "In UTF-8 begint een byte met de bits **10**. Wat weet je dan?",
            [
                "Het is een ASCII-teken",
                "Het is de eerste byte van een teken van 2 bytes",
                "Het is een volgende byte van een teken dat uit meerdere bytes bestaat",
                "Het is een ongeldige byte",
            ],
            2,
            "ASCII-bytes beginnen met 0, een leidende byte met 110, 1110 of 11110, en elke volgende byte met 10.",
            boek="19.1.2",
        ),
        voorspel(
            """
            print(0b1100 & 0b1010, 0b1100 | 0b1010)
            print(5 << 1, 20 >> 2)
            """,
            "1100 & 1010 = 1000 = 8, 1100 | 1010 = 1110 = 14. Eén plaats naar links is maal 2, twee plaatsen naar rechts is gedeeld door 4.",
            boek="19.2",
        ),
        kort("Hoeveel bytes is **3 KB**, als 1 KB = 1024 bytes?", [3 * 1024],
             "3 · 1024 = 3072. Met 1 KB = 1000 bytes zou het 3000 zijn: kijk na welke afspraak je prof gebruikt."),
    ],
}
