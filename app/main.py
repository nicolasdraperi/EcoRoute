import streamlit as st
import pandas as pd
import json

# UI charts
from ui.map import crime_map
from ui.trends import evolution_chart
from ui.correlations import crime_poverty_scatter
from ui.poverty import poverty_bar

# IA
from services.llm import (
    analyse_tendances,
    rapport_territoire,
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
# LOAD DATA
# =========================
@st.cache_data
@st.cache_data
def load_data():
    df = pd.read_csv("app/data/processed/crimes_enriched.csv")

    df["Code_departement"] = df["Code_departement"].astype(str).str.zfill(2)

    df["taux_pour_mille"] = (
        df["taux_pour_mille"]
        .astype(str)
        .str.replace(",", ".", regex=False)
        .astype(float)
    )

    return df



@st.cache_data
def load_geojson():
    with open("app/data/raw/departements.geojson", "r", encoding="utf-8") as f:
        return json.load(f)


df = load_data()
geojson = load_geojson()

# =========================
# HEADER
# =========================
st.markdown("## 🏛️ SafeCity Dashboard")

available_years = sorted(df["annee"].unique())

col_period, _ = st.columns([1, 5])
with col_period:
    selected_year = st.selectbox(
        "Période",
        available_years,
        index=len(available_years) - 1
    )

st.markdown("---")

# =========================
# FILTER BY INDICATOR
# =========================
st.markdown("### Filtrer par type de crime")

indicators = sorted(df["indicateur"].unique())

selected_indicator = st.selectbox(
    "Indicateur",
    indicators
)

st.markdown("---")

# =========================
# FILTER DATA
# =========================
df_filtered = df[
    (df["annee"] == selected_year)
    & (df["indicateur"] == selected_indicator)
]

# =========================
# MAIN LAYOUT
# =========================
left_col, right_col = st.columns([2, 1])

# =========================
# LEFT COLUMN
# =========================
with left_col:
    st.markdown("### Carte de France")

    fig_map = crime_map(
        df_filtered,
        geojson,
        value_col="taux_pour_mille",
        title=f"{selected_indicator} – {selected_year}"
    )

    st.plotly_chart(fig_map, width="stretch")

    # =========================
    # EVOLUTION TEMPORELLE
    # =========================
    st.markdown("### Évolution nationale")

    df_trend = (
        df[df["indicateur"] == selected_indicator]
        .groupby("annee", as_index=False)["taux_pour_mille"]
        .mean()
    )

    fig_trend = evolution_chart(
        df_trend,
        x="annee",
        y="taux_pour_mille",
        title="Évolution moyenne nationale",
        y_label="Taux pour 1 000 habitants"
    )

    st.plotly_chart(fig_trend, width="stretch")


# =========================
# RIGHT COLUMN
# =========================
with right_col:
    st.markdown("### Statistiques clés")

    st.metric(
        "Taux moyen",
        f"{df_filtered['taux_pour_mille'].mean():.2f}"
    )

    st.metric(
        "Taux max",
        f"{df_filtered['taux_pour_mille'].max():.2f}"
    )

    top_dep = df_filtered.loc[
        df_filtered["taux_pour_mille"].idxmax()
    ]["Code_departement"]

    st.metric("Département le plus touché", top_dep)

    st.markdown("---")

    # =========================
    # IA ANALYSE
    # =========================
    st.markdown("### Analyse IA")

    summary_stats = {
    "annee": int(selected_year),
    "indicateur": selected_indicator,
    "taux_moyen": float(df_filtered["taux_pour_mille"].mean()),
    "taux_max": float(df_filtered["taux_pour_mille"].max()),
    "taux_min": float(df_filtered["taux_pour_mille"].min()),
    "taux_pauvrete_moyen": float(df_filtered["taux_pauvrete"].mean()),
}


    if st.button("Analyser avec l'IA"):
        st.markdown(
            analyse_tendances(
                "France métropolitaine",
                summary_stats
            )
        )
    else:
        st.info("Clique pour générer une analyse automatique.")

# =========================
# POVERTY SECTION
# =========================
st.markdown("---")
st.markdown("## Pauvreté et criminalité")

col1, col2 = st.columns(2)

with col1:
    fig_poverty = poverty_bar(
        df_filtered.sort_values("taux_pauvrete", ascending=False).head(15),
        title="Taux de pauvreté – Top départements"
    )
    st.plotly_chart(fig_poverty, width="stretch")


with col2:
    fig_corr = crime_poverty_scatter(
        df_filtered,
        crime_col="taux_pour_mille",
        title="Corrélation pauvreté ↔ criminalité"
    )
    st.plotly_chart(fig_corr, width="stretch")


# =========================
# CHATBOT IA
# =========================
st.markdown("---")
st.markdown("### Assistant IA")

question = st.text_input(
    "Pose une question sur les statistiques"
)

if st.button("Envoyer"):
    if question.strip():
        context = {
            "annee": selected_year,
            "indicateur": selected_indicator,
            "stats": summary_stats,
        }
        st.markdown(chatbot_stats(question, context))
    else:
        st.warning("Merci de saisir une question.")
