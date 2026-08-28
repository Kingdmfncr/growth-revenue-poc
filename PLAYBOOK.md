# Playbook — Centralisation Sell-In / Sell-Out & Profit Pool

> Guide opératoire structuré en 4 volets (Définitions / Process / Documentation / Templates).
> Projet personnel (POC), données simulées, aucun outil de panel ou ERP propriétaire — voir [`README.md`](README.md).
> **Dernière mise à jour** : 08/08/2026

---

## 1. Définitions

| Terme | Définition |
|---|---|
| **Sell-in** | Ventes du fabricant/marque vers le distributeur |
| **Sell-out** | Ventes du distributeur vers le consommateur final |
| **Écart sell-in/sell-out** | Signal de risque de surstock quand le sell-in dépasse durablement le sell-out |
| **Profit pool** | Répartition de la marge totale par catégorie de produit |
| **Élasticité-prix** | Sensibilité du volume vendu à une variation de prix |

## 2. Process

```mermaid
flowchart LR
    A[Ventes sell-in & sell-out<br/>par catégorie/enseigne] --> B[Rapprochement]
    B --> C[Analyse du profit pool]
    C --> D[Simulation d'impact tarifaire]
```

1. **Collecte** — ventes distributeur et consommateur, par catégorie et enseigne.
2. **Rapprochement** — écart sell-in/sell-out mis en évidence, pas seulement les volumes bruts.
3. **Profit pool** — marge décomposée par catégorie, pour voir où la rentabilité se concentre réellement.
4. **Simulation** — impact d'une variation tarifaire sur le volume (élasticité-prix) avant décision.

**Point de décision réutilisable** : regarder le sell-in seul masque le risque de surstock — le rapprochement avec le sell-out est ce qui rend le signal actionnable, pas juste descriptif.

## 3. Documentation

- [`README.md`](README.md) — positionnement Revenue Management, disclaimer POC

## 4. Templates réutilisables

- **`generate_sell_in_out()`** (`data/demo_data.py`) — pattern de rapprochement de deux flux de vente liés, transposable à tout contexte à deux échelons (grossiste/détaillant, plateforme/vendeur).
- **`simulate_profit_pool()`** — simulation avec paramètre d'élasticité isolé de la donnée brute : pattern réutilisable pour toute simulation de sensibilité prix/volume.

**Règle de transposition** : pour un cas réel, connecter aux données de panel ou d'ERP réelles du client — le rapprochement sell-in/sell-out et la simulation d'élasticité restent identiques.

---

*Gisèle Metouck — Consultante Data Steward & Gouvernance · [GitHub](https://github.com/Kingdmfncr)*
