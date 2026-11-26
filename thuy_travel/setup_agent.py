"""Maakt (eenmalig) de Thuy Travel agent + environment aan, of werkt ze bij.

Gebruik:
    python setup_agent.py

De IDs worden bewaard in .thuy_travel_ids.json; app.py leest ze daar.
Opnieuw draaien na een wijziging in config.py maakt een nieuwe agentversie
(geen nieuwe agent).
"""

from __future__ import annotations

import json
from pathlib import Path

import anthropic

import config

IDS_FILE = Path(__file__).with_name(".thuy_travel_ids.json")


def load_ids() -> dict:
    if IDS_FILE.exists():
        return json.loads(IDS_FILE.read_text())
    return {}


def main() -> None:
    client = anthropic.Anthropic()
    ids = load_ids()

    if "environment_id" not in ids:
        env = client.beta.environments.create(
            name="thuy-travel-env", config=config.ENVIRONMENT_CONFIG
        )
        ids["environment_id"] = env.id
        print(f"Environment aangemaakt: {env.id}")

    agent_fields = dict(
        name=config.AGENT_NAME,
        model=config.MODEL,
        system=config.SYSTEM_PROMPT,
        tools=config.AGENT_TOOLS,
    )
    if "agent_id" in ids:
        agent = client.beta.agents.update(ids["agent_id"], **agent_fields)
        print(f"Agent bijgewerkt: {agent.id} (versie {agent.version})")
    else:
        agent = client.beta.agents.create(**agent_fields)
        print(f"Agent aangemaakt: {agent.id} (versie {agent.version})")
    ids["agent_id"] = agent.id
    ids["agent_version"] = agent.version

    IDS_FILE.write_text(json.dumps(ids, indent=2))
    print(f"IDs opgeslagen in {IDS_FILE.name}")


if __name__ == "__main__":
    main()
