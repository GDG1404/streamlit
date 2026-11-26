"""Offline tests (geen netwerk, geen API-sleutel nodig).

Draaien:  python -m pytest tests
"""

import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import config  # noqa: E402
from flights import search_ryanair_weekend  # noqa: E402
from tools import run_tool  # noqa: E402
from weekends import list_weekends  # noqa: E402

HOLIDAYS = {
    "test": {
        "label": "Test",
        "holidays": [
            {"name": "Kerst", "start": "2026-12-19", "end": "2027-01-03", "verified": True},
        ],
    }
}


def test_any_weekends_are_friday_to_sunday():
    weekends = list_weekends("any", weeks_ahead=4, today=date(2026, 11, 26))
    assert [w["friday"] for w in weekends] == ["2026-11-27", "2026-12-04", "2026-12-11", "2026-12-18"]
    for w in weekends:
        assert date.fromisoformat(w["friday"]).weekday() == 4
        assert date.fromisoformat(w["sunday"]).weekday() == 6


def test_school_holiday_weekends_include_friday_before_saturday_start():
    weekends = list_weekends("school_holiday", "test", today=date(2026, 11, 26), holidays=HOLIDAYS)
    assert [(w["friday"], w["sunday"]) for w in weekends] == [
        ("2026-12-18", "2026-12-20"),
        ("2026-12-25", "2026-12-27"),
        ("2027-01-01", "2027-01-03"),
    ]
    assert all(w["holiday"] == "Kerst" for w in weekends)


def test_shipped_holiday_file_loads_and_is_ordered():
    for region in ("vlaanderen", "nl_zuid"):
        weekends = list_weekends("school_holiday", region, today=date(2026, 11, 26))
        assert weekends
        fridays = [w["friday"] for w in weekends]
        assert fridays == sorted(fridays)


class FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        pass

    def json(self):
        return self._payload


class FakeSession:
    def __init__(self, payload):
        self.payload = payload
        self.params = None

    def get(self, url, params, headers, timeout):
        self.params = params
        return FakeResponse(self.payload)


def _leg(dep, arr, iata, city, price):
    return {
        "departureAirport": {"iataCode": dep},
        "arrivalAirport": {"iataCode": iata, "name": city, "city": {"name": city}},
        "departureDate": "2026-12-18T18:30:00",
        "arrivalDate": "2026-12-18T20:00:00",
        "price": {"value": price, "currencyCode": "EUR"},
    }


def test_ryanair_parsing_sorts_by_total_price():
    payload = {
        "fares": [
            {"outbound": _leg("EIN", "x", "BCN", "Barcelona", 60), "inbound": _leg("BCN", "y", "EIN", "Eindhoven", 50),
             "summary": {"price": {"value": 110}}},
            {"outbound": _leg("EIN", "x", "DUB", "Dublin", 20), "inbound": _leg("DUB", "y", "EIN", "Eindhoven", 25),
             "summary": {"price": {"value": 45}}},
        ]
    }
    fake = FakeSession(payload)
    res = search_ryanair_weekend("2026-12-18", "2026-12-20", max_price_eur=80, session=fake)
    assert [r["bestemming"] for r in res] == ["Dublin", "Barcelona"]
    assert res[0]["totaal_eur"] == 45
    assert "originIata=EIN" in res[0]["boeken"] and "destinationIata=DUB" in res[0]["boeken"]
    assert fake.params["outboundDepartureDateFrom"] == "2026-12-18"
    assert fake.params["inboundDepartureDateTo"] == "2026-12-20"
    assert fake.params["priceValueTo"] == 80


def test_run_tool_handles_errors():
    out, err = run_tool("does_not_exist", {})
    assert err
    out, err = run_tool("list_weekends", {"kind": "nope"})
    assert err and "Ongeldige invoer" in json.loads(out)["error"]
    out, err = run_tool("train_search_info", {"friday": "2026-12-04", "sunday": "2026-12-06", "origin": "tourcoing"})
    assert not err and "Paris Nord" in json.loads(out)["heen"]


def test_custom_tool_schemas_match_handlers():
    import inspect

    from tools import _HANDLERS

    for tool in config.CUSTOM_TOOLS:
        params = inspect.signature(_HANDLERS[tool["name"]]).parameters
        for prop in tool["input_schema"]["properties"]:
            assert prop in params, (tool["name"], prop)


def test_web_domains_within_limits():
    assert 1 <= len(config.WEB_DOMAINS) <= 64
    assert len(set(config.WEB_DOMAINS)) == len(config.WEB_DOMAINS)


def test_ask_loop_runs_custom_tools_and_stops_on_idle():
    from types import SimpleNamespace as NS

    import agent_runtime

    events = [
        NS(type="agent.custom_tool_use", id="sevt_1", name="train_search_info",
           input={"friday": "2026-12-04", "sunday": "2026-12-06"}),
        NS(type="session.status_idle", stop_reason=NS(type="requires_action")),
        NS(type="agent.message", content=[NS(type="text", text="Goedkoopste: 19 EUR")]),
        NS(type="session.status_idle", stop_reason=NS(type="end_turn")),
        NS(type="agent.message", content=[NS(type="text", text="mag niet meer komen")]),
    ]
    sent = []

    class Stream:
        def __enter__(self):
            return iter(events)

        def __exit__(self, *a):
            return False

    client = NS(beta=NS(sessions=NS(events=NS(
        stream=lambda session_id: Stream(),
        send=lambda session_id, events: sent.extend(events),
    ))))
    updates = list(agent_runtime.ask(client, "sesn_x", "Hallo"))
    assert [u.kind for u in updates] == ["status", "text"]
    assert updates[1].text == "Goedkoopste: 19 EUR"
    assert sent[0]["type"] == "user.message"
    assert sent[1]["type"] == "user.custom_tool_result" and sent[1]["custom_tool_use_id"] == "sevt_1"
    assert "is_error" not in sent[1]


def test_ryanair_tool_warns_when_eindhoven_closed(monkeypatch):
    import tools

    monkeypatch.setitem(tools._HANDLERS, "search_ryanair_weekend", lambda **kw: [])
    out, err = run_tool("search_ryanair_weekend", {"friday": "2027-02-12", "sunday": "2027-02-14"})
    data = json.loads(out)
    assert not err and "gesloten" in data["opmerking"] and "CRL" in data["opmerking"]
    out, _ = run_tool("search_ryanair_weekend", {"friday": "2027-02-12", "sunday": "2027-02-14", "origin": "CRL"})
    assert "gesloten" not in json.loads(out)["opmerking"]
