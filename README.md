# Centralisation Sell-In / Sell-Out & Profit Pool

⚠️ **Projet personnel (POC)** — démonstration de compétences. Données simulées, aucun outil de panel (Nielsen, IRI) ni ERP propriétaire (SAP) connecté.

Rapprochement des ventes distributeur (sell-in) et consommateur (sell-out) par catégorie et enseigne, analyse de marge, et simulation d'impact d'une variation tarifaire (élasticité-prix).

## Objectif
Démontrer la logique d'un pilotage Revenue Management en grande consommation : détection des écarts sell-in/sell-out (risque de surstock), analyse du profit pool par catégorie, simulation avant décision de pricing.

## Stack
Streamlit, Pandas, Plotly.

## Lancer en local
```
pip install -r requirements.txt
streamlit run app.py
```

Playbook complet (Définitions/Process/Documentation/Templates) : [`PLAYBOOK.md`](PLAYBOOK.md).
