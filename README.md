# Demande QA Playwright — demo (Le Zinc)

> Projet de **simulation** : réponse à une demande de tests sur une petite app Flask.  
> Détail et honnêteté portfolio → **[SIMULATION.md](SIMULATION.md)**.

---

## App (côté dev Marie)

Petite app Flask interne : réserver une table au restaurant **Le Zinc**.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Lancer

```bash
cd app
python3 server.py
```

Ouverture : http://127.0.0.1:5002

## Fonctionnalités

- Formulaire sur `/` : nom, date (JJ/MM/AAAA), nombre de convives (1–8).
- Envoi valide → page `/confirmed` avec récapitulatif.
- Champs vides ou date invalide → message d’erreur sur la même page.

## Stack

- Python 3.11+
- Flask 3.x
- Pas de base de données (réservations en mémoire pour la démo).

## Auteur

@dev-marie — dépôt créé pour démo, pas de CI pour l’instant.