import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import json
import random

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
    st.selectbox("Période", ["2021", "2022", "2023"])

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

    fake_values = {
        dep: random.uniform(0, 10) for dep in departements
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
    st.markdown("### Statistiques clés")

    st.metric("Total", "1.2M délits")
    st.metric("Évolution", "+3.2 %")
    st.metric("Top indicateur", "Vols (45 %)")

    st.markdown("---")

    st.markdown("### Analyse IA")

    st.info(
        "Les vols avec violence ont augmenté de 12 % "
        "en Île-de-France sur la période observée."
    )

# =========================
# QUESTION AREA
# =========================
st.markdown("---")
st.markdown("### 💬 Question")

st.text_input("Quel département a le plus progressé ?")
