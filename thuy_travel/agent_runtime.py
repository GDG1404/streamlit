"""Praat met de Thuy Travel agent via een Managed Agents-sessie."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass

import anthropic

from setup_agent import load_ids
from tools import run_tool


@dataclass
class Update:
    kind: str  # "text" | "status" | "error"
    text: str


TOOL_LABELS = {
    "list_weekends": "Weekends en schoolvakanties ophalen",
    "search_ryanair_weekend": "Ryanair-prijzen opzoeken",
    "train_search_info": "Treininfo Lille/Tourcoing -> Paris Nord",
    "web_search": "Zoeken op het web",
    "web_fetch": "Webpagina lezen",
}


def create_session(client: anthropic.Anthropic) -> str:
    ids = load_ids()
    if "agent_id" not in ids:
        raise RuntimeError("Nog geen agent. Draai eerst: python setup_agent.py")
    session = client.beta.sessions.create(
        agent={"type": "agent", "id": ids["agent_id"], "version": ids["agent_version"]},
        environment_id=ids["environment_id"],
        title="Thuy Travel",
    )
    return session.id


def ask(client: anthropic.Anthropic, session_id: str, question: str) -> Iterator[Update]:
    """Stuur een vraag en geef tekst/status-updates terug tot de agent klaar is."""
    with client.beta.sessions.events.stream(session_id=session_id) as stream:
        client.beta.sessions.events.send(
            session_id=session_id,
            events=[{"type": "user.message", "content": [{"type": "text", "text": question}]}],
        )
        for event in stream:
            if event.type == "agent.message":
                for block in event.content:
                    if block.type == "text":
                        yield Update("text", block.text)

            elif event.type == "agent.custom_tool_use":
                yield Update("status", TOOL_LABELS.get(event.name, event.name))
                output, is_error = run_tool(event.name, dict(event.input or {}))
                result = {
                    "type": "user.custom_tool_result",
                    "custom_tool_use_id": event.id,
                    "content": [{"type": "text", "text": output}],
                }
                if is_error:
                    result["is_error"] = True
                client.beta.sessions.events.send(session_id=session_id, events=[result])

            elif event.type == "agent.tool_use":
                yield Update("status", TOOL_LABELS.get(event.name, event.name))
                if event.evaluated_permission == "ask":
                    # Enkel webtools staan aan; die mogen gewoon draaien.
                    allow = event.name in ("web_search", "web_fetch")
                    client.beta.sessions.events.send(
                        session_id=session_id,
                        events=[{
                            "type": "user.tool_confirmation",
                            "tool_use_id": event.id,
                            "result": "allow" if allow else "deny",
                        }],
                    )

            elif event.type == "session.error":
                yield Update("error", str(getattr(event, "error", event)))

            elif event.type == "session.status_idle":
                if event.stop_reason.type != "requires_action":
                    return

            elif event.type == "session.status_terminated":
                yield Update("error", "Sessie beëindigd.")
                return
