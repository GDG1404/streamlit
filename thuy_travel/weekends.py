"""Weekend- en schoolvakantielogica voor Thuy Travel."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import date, timedelta
from pathlib import Path

HOLIDAYS_FILE = Path(__file__).with_name("school_holidays.json")


@dataclass
class Weekend:
    friday: str
    sunday: str
    holiday: str | None = None
    holiday_verified: bool | None = None


def load_holidays(path: Path = HOLIDAYS_FILE) -> dict:
    with path.open(encoding="utf-8") as f:
        return json.load(f)["regions"]


def _fridays(start: date, end: date):
    d = start + timedelta(days=(4 - start.weekday()) % 7)  # 4 = vrijdag
    while d <= end:
        yield d
        d += timedelta(days=7)


def list_weekends(
    kind: str = "any",
    region: str = "vlaanderen",
    weeks_ahead: int = 12,
    today: date | None = None,
    holidays: dict | None = None,
) -> list[dict]:
    """Geef weekends (vrijdag -> zondag) terug.

    kind="any": elk weekend in de komende `weeks_ahead` weken.
    kind="school_holiday": enkel weekends waarvan vrijdag t/m zondag binnen
    een schoolvakantie van `region` vallen (ook het weekend vlak voor de
    vakantie telt mee als de vrijdag de laatste schooldag is).
    """
    today = today or date.today()
    start = today + timedelta(days=1)

    if kind == "any":
        end = today + timedelta(weeks=weeks_ahead)
        return [
            asdict(Weekend(f.isoformat(), (f + timedelta(days=2)).isoformat()))
            for f in _fridays(start, end)
        ]

    if kind != "school_holiday":
        raise ValueError("kind moet 'any' of 'school_holiday' zijn")

    regions = holidays if holidays is not None else load_holidays()
    if region not in regions:
        raise ValueError(f"Onbekende regio '{region}'. Kies uit: {', '.join(regions)}")

    result: list[dict] = []
    for h in regions[region]["holidays"]:
        h_start = date.fromisoformat(h["start"])
        h_end = date.fromisoformat(h["end"])
        # De vrijdag vóór een vakantie die op zaterdag begint telt mee.
        first = h_start - timedelta(days=1) if h_start.weekday() == 5 else h_start
        for f in _fridays(max(first, start), h_end):
            sunday = f + timedelta(days=2)
            if sunday <= h_end:
                result.append(
                    asdict(
                        Weekend(
                            f.isoformat(),
                            sunday.isoformat(),
                            h["name"],
                            bool(h.get("verified", False)),
                        )
                    )
                )
    return result
