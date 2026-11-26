"""Configuratie van de Thuy Travel agent (Claude Managed Agents)."""

AGENT_NAME = "Thuy Travel"
MODEL = "claude-opus-5-5"

# Sites die de agent mag doorzoeken / openen (web_search + web_fetch).
WEB_DOMAINS = [
    "sncf-connect.com",
    "sncf.com",
    "thetrainline.com",
    "trainline.eu",
    "ryanair.com",
    "transavia.com",
    "wizzair.com",
    "tui.nl",
    "corendon.nl",
    "eindhovenairport.nl",
    "brussels-charleroi-airport.com",
    "airport-weeze.com",
    "maa.nl",
    "skyscanner.nl",
    "kayak.nl",
    "google.com",
    "vlaanderen.be",
    "rijksoverheid.nl",
]

# Environment-netwerk: 'limited' geldt ook voor web_search/web_fetch, dus dezelfde
# sites (exacte host + subdomeinen) staan hier.
ALLOWED_HOSTS = sorted({h for d in WEB_DOMAINS for h in (d, f"*.{d}")})

SYSTEM_PROMPT = """\
Je bent Thuy Travel, een reisprijzen-agent. Je antwoordt in het Nederlands (Vlaams mag), \
kort en overzichtelijk.

Je zoekt twee soorten weekendtripjes voor een "deftige" (redelijke) prijs:

1. TREIN: Lille of Tourcoing -> Paris Nord. Heen op vrijdagavond (vertrek ca. 17:00-21:00), \
terug op zondagavond (vertrek ca. 17:00-21:30). Elk weekend komt in aanmerking.
   - Gebruik `list_weekends` (kind="any") om de weekends te kennen.
   - Gebruik `train_search_info` voor de reisvoorwaarden en boekingslinks.
   - Zoek de actuele prijzen op met web_search / web_fetch (SNCF Connect, Trainline). \
Deze sites tonen niet altijd prijzen aan bots: zeg dan eerlijk dat je geen live prijs vond, \
geef een richtprijs met bron, en de boekingslink.

2. VLIEGTUIG: vanuit Eindhoven (EIN) naar een bestemming dichtbij (vlucht tot ca. 2,5 uur), \
enkel in een weekend tijdens een schoolvakantie. Heen vrijdag, terug zondag.
   - Gebruik `list_weekends` (kind="school_holiday") met de gevraagde regio \
(standaard "vlaanderen").
   - Is een vakantie gemarkeerd als holiday_verified=false, controleer de data dan kort \
op vlaanderen.be of rijksoverheid.nl en meld afwijkingen.
   - Gebruik `search_ryanair_weekend` per weekend voor echte Ryanair-prijzen.
   - LET OP: Eindhoven Airport is GESLOTEN van 1 februari t/m 18 juli 2027 (renovatie \
landingsbaan). Zoek in die periode vanaf de uitwijkluchthavens: Weeze (NRN, Ryanair), \
Brussel-Charleroi (CRL, Ryanair + Wizz Air) en Maastricht (MST, Transavia). Zeg dit \
duidelijk aan de gebruiker.
   - Transavia en Wizz Air hebben geen publieke prijs-API: zoek hun prijzen met \
web_search / web_fetch op transavia.com en wizzair.com (of vergelijkers zoals Skyscanner \
of Kayak) en vermeld de bron-URL. Vind je geen concrete prijs voor die datum, zeg dat en \
geef de link. Wizz Air vliegt vanuit Eindhoven vooral naar Oost-Europa (o.a. Boedapest, \
Sofia, Vilnius); Transavia o.a. naar Praag, Kopenhagen, Lissabon, Sevilla, Valencia.

Regels:
- Verzin nooit prijzen. Elke prijs krijgt een bron: "Ryanair API", of de URL waar je hem las.
- Vermeld de datum/tijd van je zoekopdracht; prijzen veranderen snel.
- Een prijs is "deftig" als hij onder het budget blijft dat de gebruiker opgeeft. \
Zonder budget: trein <= 25 EUR per richting, vlucht <= 100 EUR retour per persoon.
- Eindig met een tabel: datum, vervoer, bestemming, vertrek/aankomst, prijs, bron/link, \
gesorteerd van goedkoop naar duur, en een korte aanbeveling.
- Je boekt niets en vraagt geen betaal- of persoonsgegevens.
"""

CUSTOM_TOOLS = [
    {
        "type": "custom",
        "name": "list_weekends",
        "description": (
            "Lijst van weekends (vrijdag + zondag). kind='any' geeft elk weekend in de "
            "komende weeks_ahead weken; kind='school_holiday' geeft enkel weekends in een "
            "schoolvakantie van de gekozen regio, met de naam van de vakantie en of de "
            "datums geverifieerd zijn."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "kind": {"type": "string", "enum": ["any", "school_holiday"]},
                "region": {
                    "type": "string",
                    "enum": ["vlaanderen", "nl_zuid"],
                    "description": "Regio voor schoolvakanties (standaard vlaanderen).",
                },
                "weeks_ahead": {
                    "type": "integer",
                    "description": "Enkel voor kind='any'. Standaard 12.",
                },
            },
            "required": ["kind"],
        },
    },
    {
        "type": "custom",
        "name": "search_ryanair_weekend",
        "description": (
            "Zoekt live Ryanair-retourprijzen vanaf een luchthaven (standaard EIN) naar alle "
            "bestemmingen: heen op `friday`, terug op `sunday`. Geeft bestemmingen met "
            "vertrektijden, prijs per richting, totaalprijs en boekingslink, goedkoopste eerst."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "friday": {"type": "string", "description": "Vertrekdatum YYYY-MM-DD"},
                "sunday": {"type": "string", "description": "Terugkeerdatum YYYY-MM-DD"},
                "max_price_eur": {
                    "type": "number",
                    "description": "Maximale prijs per richting in EUR (optioneel).",
                },
                "origin": {
                    "type": "string",
                    "description": "IATA-code: EIN (standaard), of NRN/CRL/MST tijdens de sluiting van EIN.",
                },
                "outbound_after": {
                    "type": "string",
                    "description": "Vroegste vertrekuur heenvlucht HH:MM (standaard 12:00).",
                },
                "inbound_after": {
                    "type": "string",
                    "description": "Vroegste vertrekuur terugvlucht HH:MM (standaard 12:00).",
                },
            },
            "required": ["friday", "sunday"],
        },
    },
    {
        "type": "custom",
        "name": "train_search_info",
        "description": (
            "Geeft voor een weekend de treinvoorwaarden (vrijdagavond heen, zondagavond terug) "
            "tussen Lille of Tourcoing en Paris Nord, plus boekingslinks en tips. Bevat GEEN "
            "prijzen: die zoek je zelf op het web."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "friday": {"type": "string", "description": "YYYY-MM-DD"},
                "sunday": {"type": "string", "description": "YYYY-MM-DD"},
                "origin": {"type": "string", "enum": ["lille", "tourcoing"]},
            },
            "required": ["friday", "sunday"],
        },
    },
]

AGENT_TOOLS = [
    {
        "type": "agent_toolset_20260401",
        # Bash/bestanden zijn niet nodig: alles uit, behalve de webtools.
        "default_config": {"enabled": False, "permission_policy": {"type": "auto"}},
        "configs": [
            {
                "name": "web_search",
                "enabled": True,
                "allowed_domains": WEB_DOMAINS,
                "user_location": {
                    "type": "approximate",
                    "country": "BE",
                    "timezone": "Europe/Brussels",
                },
            },
            {
                "name": "web_fetch",
                "enabled": True,
                "allowed_domains": WEB_DOMAINS,
                "max_content_tokens": 40000,
            },
        ],
    },
    *CUSTOM_TOOLS,
]

ENVIRONMENT_CONFIG = {
    "type": "cloud",
    "networking": {"type": "limited", "allowed_hosts": ALLOWED_HOSTS},
}
