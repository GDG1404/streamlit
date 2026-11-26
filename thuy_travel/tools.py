"""Voert de custom tools van Thuy Travel lokaal uit."""

from __future__ import annotations

import json

import requests

from flights import search_ryanair_weekend
from trains import train_search_info
from weekends import list_weekends

_HANDLERS = {
    "list_weekends": list_weekends,
    "search_ryanair_weekend": search_ryanair_weekend,
    "train_search_info": train_search_info,
}


def run_tool(name: str, tool_input: dict) -> tuple[str, bool]:
    """Voer een tool uit. Geeft (resultaat_als_json, is_error) terug."""
    handler = _HANDLERS.get(name)
    if handler is None:
        return json.dumps({"error": f"Onbekende tool: {name}"}), True
    try:
        result = handler(**tool_input)
        if name == "search_ryanair_weekend" and not result:
            result = {"resultaten": [], "opmerking": "Geen Ryanair-vluchten gevonden voor dit weekend."}
        return json.dumps(result, ensure_ascii=False), False
    except (TypeError, ValueError) as e:
        return json.dumps({"error": f"Ongeldige invoer: {e}"}), True
    except requests.RequestException as e:
        return json.dumps({"error": f"Netwerkfout bij {name}: {e}"}), True
