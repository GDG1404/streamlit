"""Het examen volgens het leerstofoverzicht van de prof ("overzicht_examenstof.pdf").

DELEN: de onderdelen van het examen, met de punten en hoe de app helpt.
NIVEAUS: per niveau of het examenstof is, met een korte uitleg.
"""

DELEN = [
    {"punten": 2, "titel": "Opdracht in het labo", "uitleg": "Al gebeurd.", "app": ""},
    {"punten": 4, "titel": "Theorie (gesloten vragen)",
     "uitleg": "Computersysteem, decimaal ↔ hexadecimaal, ASCII en UTF-8, audio sampling, bestanden, bits en bytes, beeldverwerking, paswoorden, complexiteit, AI en LLM's.",
     "app": "Oefen dit in de drie theorieniveaus achteraan het leerpad."},
    {"punten": 4, "titel": "Programmeren in Python (gesloten vragen)",
     "uitleg": "Je krijgt code en moet zeggen wat het resultaat is. Alle data- en programmastructuren, scope en levensduur van variabelen, kopiëren van lists en dictionaries (copy, deepcopy).",
     "app": "Oefen dit met \"Wat print dit?\" en \"Meerkeuze\" in elk niveau, en met de oefeningen met het label \"Examenstof\"."},
    {"punten": 5, "titel": "Algoritme 1",
     "uitleg": "Zelf een complexer algoritme ontwikkelen. Test je inzicht in data- en programmastructuren. Representatief: Apps of the Day en de labosessies.",
     "app": "Oefen dit met \"Schrijf op papier\", vooral in de niveaus \"Labo ... op papier\"."},
    {"punten": 5, "titel": "Algoritme 2: beeldverwerking",
     "uitleg": "Een variant van het practicum beeldverwerking. Test je inzicht in beeldverwerking en matrices.",
     "app": "Komt nog: NumPy, matrices en beeldverwerking."},
]

AANTEKENING = ("Je krijgt de cheat sheet ook op het examen. Bestanden worden alleen getest via de theorie en "
               "gesloten vragen: je moet geen algoritme schrijven dat met bestanden werkt.")

NIVEAUS = {
    "recursie": (False, "Recursie staat niet in het leerstofoverzicht van de prof. Mag je overslaan; handig als extra."),
    "sets": (False, "Sets staan niet in het leerstofoverzicht van de prof. Mag je overslaan; handig als extra."),
    "exceptions": (False, "Exceptions staan niet in het leerstofoverzicht van de prof. Mag je overslaan; handig als extra."),
    "bestanden": (True, "Op het examen alleen via theorie en gesloten vragen: code lezen is genoeg, je moet geen algoritme met bestanden schrijven."),
    "functies": (True, "Scope en levensduur van variabelen staan uitdrukkelijk in de examenstof."),
    "lists": (True, "Kopiëren van lists (copy, deepcopy) staat uitdrukkelijk in de examenstof."),
    "dictionaries": (True, "Kopiëren van dictionaries (copy, deepcopy) staat uitdrukkelijk in de examenstof."),
    "theorie-data": (True, "Theorie, 4 punten op het examen (gesloten vragen). Deze uitleg komt deels uit het boek (zie de vermelding bij elke kaart) en deels uit algemene kennis, want de slides van de prof waren niet beschikbaar. Leg ze naast je eigen notities."),
    "theorie-systeem": (True, "Theorie, 4 punten op het examen (gesloten vragen). Deze uitleg komt deels uit het boek (zie de vermelding bij elke kaart) en deels uit algemene kennis, want de slides van de prof waren niet beschikbaar. Leg ze naast je eigen notities."),
    "theorie-rest": (True, "Theorie, 4 punten op het examen (gesloten vragen). Deze uitleg komt deels uit het boek (zie de vermelding bij elke kaart) en deels uit algemene kennis, want de slides van de prof waren niet beschikbaar. Leg ze naast je eigen notities."),
    "labo1": (True, "Labo-opgaves zijn representatief voor de algoritmevraag (5 punten)."),
    "labo2": (True, "Labo-opgaves zijn representatief voor de algoritmevraag (5 punten)."),
    "labo3": (True, "Labo-opgaves zijn representatief voor de algoritmevraag (5 punten). De 2D-lists zijn een eerste stap naar matrices en beeldverwerking."),
    "labo4": (True, "Labo-opgaves zijn representatief voor de algoritmevraag (5 punten)."),
}
