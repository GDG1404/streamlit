"""Het examen volgens het leerstofoverzicht van de prof ("overzicht_examenstof.pdf").

DELEN: de onderdelen van het examen, met de punten en hoe de app helpt.
NIVEAUS: per niveau of het examenstof is, met een korte uitleg.
"""

DELEN = [
    {"punten": 2, "titel": "Opdracht in het labo", "uitleg": "Al gebeurd.", "app": ""},
    {"punten": 4, "titel": "Theorie (gesloten vragen)",
     "uitleg": "Computersysteem (ook cache), decimaal ↔ binair ↔ hexadecimaal, ASCII en UTF-8, audio sampling, bestanden (ook pickle), bits en bytes, beeldverwerking, paswoorden en hashes, complexiteit, AI en LLM's. Een vorig examen vroeg ook begrippen over beveiliging (firewall, defense in depth), rollen in een softwareproject (software-architect) en de CE-markering.",
     "app": "Oefen dit in de drie theorieniveaus en in \"Oefenexamen: theorie (deel A)\", met de twaalf vragen van een vorig examen."},
    {"punten": 4, "titel": "Programmeren in Python (gesloten vragen)",
     "uitleg": "Je krijgt code en moet zeggen wat het resultaat is. Alle data- en programmastructuren, scope en levensduur van variabelen, kopiëren van lists en dictionaries (copy, deepcopy).",
     "app": "Oefen dit met \"Wat print dit?\" en \"Meerkeuze\" in elk niveau, met de oefeningen met het label \"Examenstof\", en met deel B van \"Proefexamen: programmeren en algoritmes\"."},
    {"punten": 5, "titel": "Algoritme 1",
     "uitleg": "Zelf een complexer algoritme ontwikkelen. Test je inzicht in data- en programmastructuren. Representatief: Apps of the Day en de labosessies.",
     "app": "Oefen dit met \"Schrijf op papier\", vooral in de niveaus \"Labo ... op papier\" en bij algoritme 1 van het proefexamen."},
    {"punten": 5, "titel": "Algoritme 2: beeldverwerking",
     "uitleg": "Een variant van het practicum beeldverwerking. Test je inzicht in beeldverwerking en matrices.",
     "app": "Oefen dit in \"NumPy en matrices\" (labo 5) en \"Beeldverwerking\" (labo 6, met het skelet dat je op het examen krijgt), en bij algoritme 2 van het proefexamen."},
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
    "numpy": (True, "Matrices en NumPy zijn de basis voor de algoritmevraag over beeldverwerking (5 punten)."),
    "beeld": (True, "Algoritme 2 op het examen (5 punten) is een variant van labo 6. Je krijgt het skelet; jij schrijft de matrixbewerkingen. In de app is de afbeelding 180 × 120 in plaats van 900 × 600."),
    "examen": (True, "Zelfgemaakte vragen in de stijl van het examen (geen echte examenvragen): deel B en de twee algoritmes. Maak ze op papier met alleen de cheat sheet, en kijk daarna na."),
    "examen-a": (True, "De twaalf theorievragen van een vorig examen. Theorie telt voor 4 punten. De vragen over beveiliging, softwareontwikkeling en de CE-markering stonden niet in het leerstofoverzicht: vraag na of de prof die onderwerpen behandeld heeft."),
}
