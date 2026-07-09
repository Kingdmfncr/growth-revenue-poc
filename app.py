"""Centralisation Sell-In/Sell-Out & Profit Pool — POC personnel.
Suivi ventes distributeur/consommateur, marges par catégorie/enseigne,
et simulation d'impact d'une variation tarifaire.
"""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from data.demo_data import generate_sell_in_out, simulate_profit_pool, CATEGORIES, ENSEIGNES

C_PRIMARY = "#0071E3"
C_GOOD    = "#34C759"
C_WARNING = "#FF9F0A"
C_DANGER  = "#FF3B30"
C_SURF    = "#F5F5F7"
C_TEXT    = "#1D1D1F"
C_MUTED   = "#6E6E73"
C_BORDER  = "#E8E8ED"

CHART_DEFAULTS = dict(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=C_TEXT, family="Inter, -apple-system, sans-serif", size=13),
    margin=dict(l=20, r=20, t=40, b=20),
)

st.set_page_config(page_title="Sell-In/Sell-Out & Profit Pool", page_icon="📈",
                   layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
html, body, [class*="css"] { font-family:'Inter',-apple-system,sans-serif; }
div[data-testid="stMetricValue"] { font-size: 1.7rem; font-weight: 700; }
.stTabs [aria-selected="true"] { font-weight: 700; }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_all():
    return generate_sell_in_out()


df = load_all()

with st.sidebar:
    st.markdown(
        "<div style='text-align:center;padding:12px 0;'>"
        "<div style='font-size:1.8rem;'>📈</div>"
        f"<div style='color:{C_PRIMARY};font-size:1.05rem;font-weight:700;'>Sell-In / Sell-Out</div>"
        f"<div style='color:{C_MUTED};font-size:0.72rem;'>Profit Pool & Revenue Management</div>"
        "</div>", unsafe_allow_html=True)
    st.markdown(f"<hr style='border-color:{C_BORDER};'>", unsafe_allow_html=True)

    cats = st.multiselect("Catégories", CATEGORIES, default=CATEGORIES)
    enseignes_sel = st.multiselect("Enseignes", ENSEIGNES, default=ENSEIGNES)

    st.markdown(f"<hr style='border-color:{C_BORDER};'>", unsafe_allow_html=True)
    st.markdown(
        f"<div style='background:{C_SURF};border-radius:8px;padding:10px;font-size:0.75rem;color:{C_MUTED};'>"
        "⚠️ <strong>Projet personnel (POC)</strong><br>"
        "Démonstration de compétences — données simulées, aucun outil de panel (Nielsen, IRI) "
        "ni ERP propriétaire connecté."
        "</div>", unsafe_allow_html=True)

dff = df[df["categorie"].isin(cats) & df["enseigne"].isin(enseignes_sel)]

st.title("Centralisation Sell-In / Sell-Out & Profit Pool")
st.caption("Rapprochement des ventes distributeur (sell-in) et consommateur (sell-out), analyse de marge par catégorie/enseigne, simulation tarifaire.")

tabs = st.tabs(["Vue d'ensemble", "Par catégorie", "Sell-In vs Sell-Out", "Simulation prix"])

with tabs[0]:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("CA total", f"{dff['ca_eur'].sum():,.0f} €".replace(",", " "))
    c2.metric("Marge totale", f"{dff['marge_eur'].sum():,.0f} €".replace(",", " "))
    c3.metric("Taux de marge", f"{dff['marge_eur'].sum() / dff['ca_eur'].sum() * 100:.1f}%" if dff['ca_eur'].sum() else "—")
    c4.metric("Volume sell-out", f"{dff['sell_out_unites'].sum():,.0f}".replace(",", " "))

    col1, col2 = st.columns(2)
    with col1:
        ca_cat = dff.groupby("categorie")["ca_eur"].sum().sort_values()
        fig = go.Figure(go.Bar(x=ca_cat.values, y=ca_cat.index, orientation="h", marker_color=C_PRIMARY))
        fig.update_layout(title="CA par catégorie", height=340, **CHART_DEFAULTS)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        marge_ens = dff.groupby("enseigne")["marge_eur"].sum().sort_values()
        fig = go.Figure(go.Bar(x=marge_ens.values, y=marge_ens.index, orientation="h", marker_color=C_GOOD))
        fig.update_layout(title="Marge par enseigne", height=340, **CHART_DEFAULTS)
        st.plotly_chart(fig, use_container_width=True)

with tabs[1]:
    for cat in cats:
        c = dff[dff["categorie"] == cat]
        if c.empty:
            continue
        taux_marge = c["marge_eur"].sum() / c["ca_eur"].sum() * 100 if c["ca_eur"].sum() else 0
        color = C_GOOD if taux_marge > 40 else C_WARNING if taux_marge > 25 else C_DANGER
        st.markdown(
            f"<div style='background:#fff;border-left:4px solid {color};border-radius:0 8px 8px 0;"
            f"padding:14px 18px;margin:8px 0;box-shadow:0 1px 3px rgba(0,0,0,0.04);'>"
            f"<strong>{cat}</strong> — Taux de marge <strong>{taux_marge:.1f}%</strong><br>"
            f"<span style='color:{C_MUTED};font-size:0.85rem;'>CA {c['ca_eur'].sum():,.0f} € · "
            f"Marge {c['marge_eur'].sum():,.0f} €</span></div>".replace(",", " "),
            unsafe_allow_html=True)

with tabs[2]:
    fig = go.Figure()
    agg = dff.groupby("mois")[["sell_in_unites", "sell_out_unites"]].sum().sort_index()
    fig.add_trace(go.Bar(x=agg.index, y=agg["sell_in_unites"], name="Sell-In (distributeur)", marker_color=C_PRIMARY))
    fig.add_trace(go.Bar(x=agg.index, y=agg["sell_out_unites"], name="Sell-Out (consommateur)", marker_color=C_GOOD))
    fig.update_layout(title="Sell-In vs Sell-Out par mois", barmode="group", height=400, **CHART_DEFAULTS)
    st.plotly_chart(fig, use_container_width=True)

    ecart = (agg["sell_in_unites"] - agg["sell_out_unites"]).iloc[-1]
    if ecart > agg["sell_out_unites"].iloc[-1] * 0.15:
        st.warning(f"⚠️ Écart sell-in/sell-out important sur le dernier mois ({ecart:,.0f} unités) — risque de surstock distributeur.".replace(",", " "))

with tabs[3]:
    st.markdown("### Simulation d'impact d'une variation tarifaire")
    st.markdown(
        f"<p style='color:{C_MUTED};font-size:0.85rem;'>Hypothèse d'élasticité-prix standard (-0.6) : "
        f"simulation de première approche, à affiner avec des données réelles.</p>", unsafe_allow_html=True)

    hausse = st.slider("Variation de prix (%)", -15, 20, 5)
    res = simulate_profit_pool(dff, hausse)

    c1, c2, c3 = st.columns(3)
    c1.metric("Volume simulé", f"{res['volume_simule']:,.0f}".replace(",", " "),
              delta=f"{res['volume_simule'] - res['volume_actuel']:+,.0f}".replace(",", " "))
    c2.metric("CA simulé", f"{res['ca_simule']:,.0f} €".replace(",", " "),
              delta=f"{res['ca_simule'] - res['ca_actuel']:+,.0f} €".replace(",", " "))
    c3.metric("Marge simulée", f"{res['marge_simulee']:,.0f} €".replace(",", " "),
              delta=f"{res['marge_simulee'] - res['marge_actuelle']:+,.0f} €".replace(",", " "))
