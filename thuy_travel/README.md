# 🚆✈️ Thuy Travel

Thuy Travel is een reisagent die weekendtripjes voor een deftige prijs zoekt:

1. **Met de trein van Lille of Tourcoing naar Paris Nord.** Je vertrekt op vrijdagavond en komt zondagavond terug. Elk weekend komt in aanmerking.
2. **Met het vliegtuig vanuit Eindhoven (EIN) naar een bestemming dichtbij.** Je vliegt op vrijdag heen en op zondag terug, en enkel in weekends die in een **schoolvakantie** vallen. Je kiest zelf de regio: Vlaanderen of Nederland-Zuid.

Je stelt je vraag in een Streamlit-chat. De agent zelf draait op **Claude Managed Agents** (`claude-opus-5-5`).

## Hoe het werkt

| Onderdeel | Bron |
|---|---|
| Weekends en schoolvakanties | `school_holidays.json` (zelf aan te passen) + tool `list_weekends` |
| Vluchtprijzen | Ryanair fare-finder: live prijzen, maar een **niet-officiële** API |
| Treinprijzen | SNCF en Trainline hebben geen publieke prijs-API. De agent zoekt de prijzen op het web (`web_search`/`web_fetch`) en vermeldt altijd de bron. Vindt hij geen live prijs, dan zegt hij dat en geeft hij de boekingslink. |
| Transavia / Wizz Air | Geen publieke prijs-API: de agent zoekt op transavia.com, wizzair.com en vergelijkers, met bron-URL |
| Sluiting Eindhoven | **EIN is dicht van 1 feb t/m 18 jul 2027.** De agent wijkt dan uit naar Weeze (NRN), Brussel-Charleroi (CRL) of Maastricht (MST) |

De drie eigen tools (`list_weekends`, `search_ryanair_weekend`, `train_search_info`) draaien **op je eigen computer**, in de Streamlit-app. De agent kan op het web alleen de sites uit `config.py` → `WEB_DOMAINS` bereiken. Bash en bestandstools staan uit.

## Installatie

```bash
cd thuy_travel
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...      # of: ant auth login
python setup_agent.py                     # eenmalig: maakt agent + environment aan
streamlit run app.py
```

`setup_agent.py` bewaart de IDs in `.thuy_travel_ids.json`. Pas je `config.py` aan (prompt, sites, model)? Draai het script dan opnieuw. Het maakt dan een nieuwe **versie** van dezelfde agent, geen nieuwe agent.

## Gebruik

Je stelt in de zijbalk de regio, de vertrekplaats en je budgetten in. Daarna klik je op een snelknop of stel je zelf een vraag:

- "Wat is het goedkoopste treinweekend naar Parijs in januari, vertrek in Tourcoing?"
- "Welke vluchten vanuit Eindhoven kosten minder dan 80 euro retour in de krokusvakantie?"
- "Vergelijk de trein naar Parijs met een vlucht naar Londen of Dublin voor het eerste weekend van de paasvakantie."

## Let op

- **Controleer de schoolvakantiedata.** De Vlaamse data voor 2026-2027 staan nog als `verified: false` in `school_holidays.json`, omdat de bronnen elkaar tegenspraken. De agent controleert ze online. Kloppen ze, of heb je ze zelf nagekeken, zet dan `verified` op `true`.
- **De Ryanair-API is niet officieel** en kan zonder waarschuwing veranderen. Geeft de tool een fout, dan meldt de agent dat.
- **Kosten:** Managed Agents is in beta. Je betaalt voor de tokens plus de looptijd van de sessie. De sessiegeschiedenis blijft bewaard tot je ze verwijdert.
- De agent **boekt niets**. Hij geeft prijzen en links.

## Tests

```bash
python -m pytest tests
```

De tests werken offline. Ze hebben geen netwerk en geen API-sleutel nodig.
