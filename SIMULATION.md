# Simulation — demande de tests application

Exercice **personnel** (portfolio / entraînement QA), réalisé **en solo**.

## Ce que simule ce dépôt

- **`DEMANDE_QA.md`** : brief client (comme un message d’une dev).
- **`app/`** + **`README.md` (partie Marie)** : livrable dev minimal, sans suite de tests fournie.
- **Le reste** (`pages/`, `tests/`, `conftest.py`, `report.txt`) : travail **QA** (exploratoire + automatisation Playwright/pytest).

Ce n’est **pas** une mission réelle ni un client externe.

## Parcours QA

1. Lecture de `DEMANDE_QA.md`
2. Installation (venv, dépendances, Chromium Playwright)
3. Tests exploratoires manuels
4. POM + `conftest` (reset, viewport)
5. Suite pytest — 13 tests, alignés sur les 4 points du brief
6. Compte-rendu : `report.txt`

## Lancer les tests

Terminal 1 :

```bash
cd app && python3 server.py
```

Terminal 2 (racine du repo, venv activé) :

```bash
pytest tests/test_booking.py -q
```

## Auteur de la partie QA

Choukri — démonstration pour entretien / portfolio SDET–QA.