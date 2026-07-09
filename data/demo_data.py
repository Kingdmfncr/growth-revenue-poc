"""Donnees demo — ventes Sell-In/Sell-Out simulees. Aucune donnee reelle,
aucun outil de panel (Nielsen, IRI) ni ERP (SAP) connecte."""
import random
from datetime import date, timedelta

import pandas as pd

random.seed(17)

CATEGORIES = ["Epicerie sucree", "Boissons", "Hygiene & Beaute", "Entretien", "Surgeles"]
ENSEIGNES = ["Enseigne A (national)", "Enseigne B (national)", "Enseigne C (regional)",
             "Enseigne D (proximite)", "E-commerce"]


def generate_sell_in_out(mois: int = 12) -> pd.DataFrame:
    today = date.today()
    rows = []
    for cat in CATEGORIES:
        cout_unitaire = random.uniform(1.2, 6.5)
        prix_vente = cout_unitaire * random.uniform(1.6, 2.3)
        for enseigne in ENSEIGNES:
            base_volume = random.randint(8_000, 60_000)
            for m in range(mois, 0, -1):
                mois_date = (today.replace(day=1) - timedelta(days=30 * m)).strftime("%Y-%m")
                sell_in = int(base_volume * random.uniform(0.85, 1.15))
                sell_out = int(sell_in * random.uniform(0.80, 1.05))  # stock chez le distributeur fluctue
                ca = round(sell_out * prix_vente, 2)
                marge = round(sell_out * (prix_vente - cout_unitaire), 2)
                rows.append({
                    "mois": mois_date, "categorie": cat, "enseigne": enseigne,
                    "sell_in_unites": sell_in, "sell_out_unites": sell_out,
                    "ca_eur": ca, "marge_eur": marge,
                    "prix_moyen": round(prix_vente, 2),
                })
    return pd.DataFrame(rows)


def simulate_profit_pool(df: pd.DataFrame, hausse_prix_pct: float, elasticite: float = -0.6) -> dict:
    """Simulation simple : impact d'une variation de prix sur le volume et la marge,
    avec une elasticite-prix standard (hypothese de premiere approche)."""
    ca_actuel = df["ca_eur"].sum()
    marge_actuelle = df["marge_eur"].sum()
    volume_actuel = df["sell_out_unites"].sum()

    variation_volume_pct = elasticite * hausse_prix_pct
    volume_simule = volume_actuel * (1 + variation_volume_pct / 100)
    prix_moyen_pondere = ca_actuel / volume_actuel if volume_actuel else 0
    prix_simule = prix_moyen_pondere * (1 + hausse_prix_pct / 100)
    ca_simule = volume_simule * prix_simule

    cout_moyen_pondere = (df["ca_eur"].sum() - df["marge_eur"].sum()) / volume_actuel if volume_actuel else 0
    marge_simulee = volume_simule * (prix_simule - cout_moyen_pondere)

    return {
        "ca_actuel": ca_actuel, "ca_simule": ca_simule,
        "marge_actuelle": marge_actuelle, "marge_simulee": marge_simulee,
        "volume_actuel": volume_actuel, "volume_simule": volume_simule,
    }
