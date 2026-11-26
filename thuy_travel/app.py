"""Thuy Travel - Streamlit-app.

Start met:  streamlit run app.py
"""

from __future__ import annotations

import anthropic
import streamlit as st

from agent_runtime import ask, create_session
from weekends import list_weekends, load_holidays

st.set_page_config(page_title="Thuy Travel", page_icon="🚆")
st.title("🚆✈️ Thuy Travel")
st.caption("Weekendjes Parijs met de trein of een vliegtuigtripje vanuit Eindhoven, voor een deftige prijs.")


@st.cache_resource
def get_client() -> anthropic.Anthropic:
    return anthropic.Anthropic()


holidays = load_holidays()

with st.sidebar:
    st.header("Instellingen")
    region = st.selectbox(
        "Schoolvakanties van",
        options=list(holidays),
        format_func=lambda k: holidays[k]["label"],
    )
    origin = st.radio("Trein vertrekt in", ["Lille", "Tourcoing"], horizontal=True)
    train_budget = st.number_input("Treinbudget per richting (EUR)", 5, 200, 25, step=5)
    flight_budget = st.number_input("Vliegbudget retour p.p. (EUR)", 20, 500, 100, step=10)
    weeks = st.slider("Treinweekends: aantal weken vooruit", 2, 26, 8)

    st.subheader("Weekends in schoolvakanties")
    for w in list_weekends("school_holiday", region):
        mark = "" if w["holiday_verified"] else " ⚠️"
        st.write(f"{w['friday']} → {w['sunday']} · {w['holiday']}{mark}")
    st.caption("⚠️ = datum nog niet geverifieerd; de agent checkt dit online.")

    if st.button("Nieuw gesprek"):
        st.session_state.pop("session_id", None)
        st.session_state.messages = []
        st.rerun()

st.session_state.setdefault("messages", [])

PRESETS = {
    "🚆 Trein naar Parijs": (
        f"Zoek de goedkoopste treinweekends van {origin} naar Paris Nord in de komende "
        f"{weeks} weken: vrijdagavond heen, zondagavond terug. Budget: {train_budget} EUR "
        "per richting."
    ),
    "✈️ Vliegen vanuit Eindhoven": (
        "Zoek vluchten vanuit Eindhoven naar een bestemming dichtbij voor een weekend "
        f"(vrijdag heen, zondag terug) in de schoolvakanties van regio '{region}'. "
        f"Budget: {flight_budget} EUR retour per persoon. Neem Ryanair, Transavia en "
        "Wizz Air mee, en gebruik uitwijkluchthavens als Eindhoven gesloten is."
    ),
    "🔀 Vergelijk beide": (
        f"Vergelijk voor de schoolvakantieweekends (regio '{region}') een treinweekend "
        f"{origin} -> Paris Nord (budget {train_budget} EUR per richting) met een vlucht vanuit "
        f"Eindhoven (budget {flight_budget} EUR retour). Wat is de beste deal?"
    ),
}

cols = st.columns(len(PRESETS))
preset_prompt = None
for col, (label, text) in zip(cols, PRESETS.items()):
    if col.button(label, use_container_width=True):
        preset_prompt = text

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Vraag iets aan Thuy Travel...") or preset_prompt

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    client = get_client()
    with st.chat_message("assistant"):
        try:
            if "session_id" not in st.session_state:
                st.session_state.session_id = create_session(client)
            parts: list[str] = []
            out = st.empty()
            with st.status("Thuy Travel is aan het zoeken...", expanded=False) as status:
                for update in ask(client, st.session_state.session_id, prompt):
                    if update.kind == "text":
                        parts.append(update.text)
                        out.markdown("\n\n".join(parts))
                    elif update.kind == "status":
                        status.write(f"• {update.text}")
                    else:
                        st.error(update.text)
                status.update(label="Klaar", state="complete")
            answer = "\n\n".join(parts) or "_(geen antwoord ontvangen)_"
        except (RuntimeError, anthropic.APIError) as e:
            answer = f"⚠️ {e}"
            st.error(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
