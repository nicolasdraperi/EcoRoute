import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import json
import random

# 👇 IMPORT IA : depuis le dossier voisin "services"
from services.llm import (
    analyse_tendances,
    rapport_territoire,
    comparaison_territoires,
    chatbot_stats,
)

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="SafeCity Dashboard",
    page_icon="🏛️",
    layout="wide"
)

# =========================
# HEADER
# =========================
st.markdown("## 🏛️ SafeCity Dashboard")

col_period, _ = st.columns([1, 5])
with col_period:
    selected_year = st.selectbox("Période", ["2019", "2020", "2021", "2022", "2023"])

st.markdown("---")

# =========================
# FILTER BY INDICATOR
# =========================
st.markdown("### 🔎 Filtrer par type de crime")

selected_indicator = st.selectbox(
    "Indicateur",
    [
        "Homicides",
        "Vols de véhicule",
        "Cambriolages de logement",
        "Violences physiques intrafamiliales",
        "Trafic de stupéfiants",
    ]
)

st.markdown("---")

# =========================
# MAIN LAYOUT
# =========================
left_col, right_col = st.columns([2, 1])

# =========================
# LEFT COLUMN
# =========================
with left_col:
    st.markdown("### 🗺️ Carte de France")

    # =========================
    # LOAD GEOJSON
    # =========================
    with open("app/data/raw/departements.geojson", "r", encoding="utf-8") as f:
        geojson = json.load(f)

    # =========================
    # FAKE DATA
    # =========================
    departements = [feat["properties"]["code"] for feat in geojson["features"]]

    fake_values = {dep: random.uniform(0, 10) for dep in departements}

    # Résumé de stats simplifié pour l'IA (sera réutilisé à droite)
    values_list = list(fake_values.values())
    summary_stats = {
        "indicateur": selected_indicator,
        "annee": selected_year,
        "valeurs_par_departement": fake_values,
        "valeur_min": min(values_list),
        "valeur_max": max(values_list),
        "valeur_moyenne": sum(values_list) / len(values_list),
        "unite": "taux pour 1 000 habitants (FAUX DATA POUR DEMO)",
    }

    # =========================
    # CHOROPLETH MAP
    # =========================
    fig_map = px.choropleth(
        locations=list(fake_values.keys()),
        geojson=geojson,
        color=list(fake_values.values()),
        featureidkey="properties.code",
        color_continuous_scale="Reds",
        scope="europe",
        labels={"color": "Taux (pour 1 000)"}
    )

    fig_map.update_geos(
        fitbounds="locations",
        visible=False
    )

    fig_map.update_layout(
        height=450,
        margin=dict(l=0, r=0, t=0, b=0)
    )

    st.plotly_chart(fig_map, use_container_width=True)

    # =========================
    # GRAPH EVOLUTION (FAKE)
    # =========================
    st.markdown("### Graphique évolution")

    fig_line = go.Figure()
    fig_line.add_trace(
        go.Scatter(
            x=["2019", "2020", "2021", "2022", "2023"],
            y=[100, 120, 140, 160, 180],
            mode="lines+markers"
        )
    )

    fig_line.update_layout(
        height=250,
        margin=dict(l=0, r=0, t=10, b=0)
    )

    st.plotly_chart(fig_line, use_container_width=True)

# =========================
# RIGHT COLUMN
# =========================
with right_col:
    st.markdown("### Statistiques clés (données factices)")

    st.metric("Total", "1.2M délits")
    st.metric("Évolution", "+3.2 %")
    st.metric("Top indicateur", "Vols (45 %)")

    st.markdown("---")

    st.markdown("### 🤖 Analyse IA des tendances")

    # Bouton pour déclencher l'analyse IA à partir des fake_values
    if st.button("Analyser les tendances avec l'IA", key="btn_analyse_ia"):
        analyse_text = analyse_tendances(
            "France métropolitaine (données factices)",
            summary_stats
        )
        st.markdown(analyse_text)
    else:
        st.info(
            "Clique sur le bouton pour générer une analyse IA des tendances "
            "à partir de la carte et des données simulées."
        )

    st.markdown("---")
    st.markdown("### 🧾 Rapport IA synthétique")

    with st.expander("Générer un rapport IA sur l'indicateur sélectionné"):
        if st.button("Générer le rapport IA", key="btn_rapport_ia"):
            full_context = {
                "indicateur": selected_indicator,
                "annee": selected_year,
                "valeurs_par_departement": fake_values,
                "statistiques": summary_stats,
                "commentaire": "Données purement factices pour démonstration de l'IA.",
            }
            rapport_text = rapport_territoire(
                "France métropolitaine (données factices)",
                full_context
            )
            st.markdown(rapport_text)

# =========================
# QUESTION AREA - CHATBOT IA
# =========================
st.markdown("---")
st.markdown("### 💬 Assistant IA sur les statistiques")

question = st.text_input(
    "Pose une question (ex : Quel département a le plus progressé ?)"
)

if st.button("Envoyer la question au chatbot", key="btn_chatbot"):
    if question.strip():
        chatbot_context = {
            "description": "Données factices sur la délinquance par département",
            "annee": selected_year,
            "indicateur": selected_indicator,
            "valeurs_par_departement": fake_values,
        }
        answer = chatbot_stats(question, chatbot_context)
        st.markdown(answer)
    else:
        st.warning("Merci de saisir une question avant d'envoyer.")
