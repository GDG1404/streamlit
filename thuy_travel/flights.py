"""Goedkope Ryanair-retourtjes vanaf Eindhoven (EIN) voor een weekend.

Gebruikt de publieke (niet-officiële) fare-finder van Ryanair. Ryanair is de
grootste maatschappij op Eindhoven Airport; Transavia en Wizz Air zoekt de
agent zelf op het web.
"""

from __future__ import annotations

from datetime import date, timedelta

import requests

# Eindhoven Airport is dicht voor renovatie van de landingsbaan (bron: transavia.com,
# "Tijdelijke sluiting Eindhoven Airport 2027"). Uitwijken: Weeze (NRN, Ryanair),
# Brussel-Charleroi (CRL, Ryanair + Wizz Air), Maastricht (MST, Transavia).
EIN_CLOSED = ("2027-02-01", "2027-07-18")
ALTERNATIVE_AIRPORTS = {"NRN": "Weeze", "CRL": "Brussel-Charleroi", "MST": "Maastricht"}

FARE_FINDER_URL = "https://services-api.ryanair.com/farfnd/v4/roundTripFares"
HEADERS = {"User-Agent": "Mozilla/5.0 (thuy-travel)", "Accept": "application/json"}


def _booking_link(origin: str, dest: str, out_date: str, in_date: str) -> str:
    return (
        "https://www.ryanair.com/nl/nl/trip/flights/select?adults=1&teens=0&children=0&infants=0"
        f"&dateOut={out_date}&dateIn={in_date}&isReturn=true"
        f"&originIata={origin}&destinationIata={dest}"
    )


def search_ryanair_weekend(
    friday: str,
    sunday: str,
    max_price_eur: float | None = None,
    origin: str = "EIN",
    outbound_after: str = "12:00",
    inbound_after: str = "12:00",
    flexible_days: int = 0,
    limit: int = 15,
    session: requests.Session | None = None,
) -> list[dict]:
    """Zoek retourvluchten: heen op vrijdag, terug op zondag (± flexible_days).

    Geeft een lijst gesorteerd op totaalprijs terug.
    """
    fri = date.fromisoformat(friday)
    sun = date.fromisoformat(sunday)
    flex = timedelta(days=max(0, min(flexible_days, 1)))
    params = {
        "departureAirportIataCode": origin,
        "outboundDepartureDateFrom": (fri - flex).isoformat(),
        "outboundDepartureDateTo": fri.isoformat(),
        "inboundDepartureDateFrom": sun.isoformat(),
        "inboundDepartureDateTo": (sun + flex).isoformat(),
        "outboundDepartureTimeFrom": outbound_after,
        "outboundDepartureTimeTo": "23:59",
        "inboundDepartureTimeFrom": inbound_after,
        "inboundDepartureTimeTo": "23:59",
        "currency": "EUR",
        "market": "nl-nl",
        "adultPaxCount": 1,
    }
    if max_price_eur:
        params["priceValueTo"] = max_price_eur

    http = session or requests
    resp = http.get(FARE_FINDER_URL, params=params, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    fares = resp.json().get("fares", [])

    results = []
    for fare in fares:
        out, inb = fare["outbound"], fare["inbound"]
        total = fare.get("summary", {}).get("price", {}).get("value")
        if total is None:
            total = out["price"]["value"] + inb["price"]["value"]
        dest = out["arrivalAirport"]
        results.append(
            {
                "bestemming": dest.get("city", {}).get("name") or dest.get("name"),
                "luchthaven": f'{dest.get("name")} ({dest["iataCode"]})',
                "heen_vertrek": out["departureDate"],
                "heen_aankomst": out.get("arrivalDate"),
                "terug_vertrek": inb["departureDate"],
                "terug_aankomst": inb.get("arrivalDate"),
                "prijs_heen_eur": out["price"]["value"],
                "prijs_terug_eur": inb["price"]["value"],
                "totaal_eur": round(total, 2),
                "boeken": _booking_link(
                    origin, dest["iataCode"], out["departureDate"][:10], inb["departureDate"][:10]
                ),
            }
        )
    results.sort(key=lambda r: r["totaal_eur"])
    return results[:limit]
