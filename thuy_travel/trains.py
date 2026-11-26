"""Trein Lille / Tourcoing -> Paris Nord.

SNCF en Trainline bieden geen publieke prijs-API (en blokkeren scrapers), dus
deze tool geeft de agent zoekopdrachten en boekingslinks; de prijzen zoekt de
agent zelf op het web en hij vermeldt altijd waar een prijs vandaan komt.
"""

from __future__ import annotations

from datetime import date

ORIGINS = {
    "lille": {
        "naam": "Lille (Lille-Flandres of Lille-Europe)",
        "opmerking": "TGV INOUI ~1u, ongeveer elk uur.",
    },
    "tourcoing": {
        "naam": "Tourcoing",
        "opmerking": "Enkele rechtstreekse TGV INOUI per dag (~1u10); anders via Lille.",
    },
}


def train_search_info(friday: str, sunday: str, origin: str = "lille") -> dict:
    """Geef de reisvoorwaarden + links terug waarmee de agent prijzen opzoekt."""
    origin = origin.lower()
    if origin not in ORIGINS:
        raise ValueError("origin moet 'lille' of 'tourcoing' zijn")
    fri = date.fromisoformat(friday)
    sun = date.fromisoformat(sunday)
    o = ORIGINS[origin]
    return {
        "heen": f"{o['naam']} -> Paris Nord, vrijdag {fri:%d/%m/%Y}, vertrek tussen 17:00 en 21:00",
        "terug": f"Paris Nord -> {o['naam']}, zondag {sun:%d/%m/%Y}, vertrek tussen 17:00 en 21:30",
        "opmerking": o["opmerking"],
        "links": {
            "SNCF Connect": "https://www.sncf-connect.com/",
            "Trainline": "https://www.thetrainline.com/nl/treintijden/lille-naar-parijs",
        },
        "tips": [
            "Kortingskaart 'Carte Avantage' (12-27, 28-59 of 60+) geeft ~30% korting.",
            "Prijzen dalen zelden vlak voor vertrek: 1-3 maanden vooraf boeken is meestal goedkoopst.",
            "Richtwaarde 'deftige prijs' Lille-Paris: <= 25 EUR per richting (instelbaar in de app).",
        ],
    }
