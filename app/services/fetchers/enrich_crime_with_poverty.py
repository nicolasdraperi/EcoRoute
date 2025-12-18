import pandas as pd

# =========================
# CONFIG
# =========================
CRIME_FILE = "app/data/processed/crimes_clean.csv"
POVERTY_FILE = "app/data/processed/poverty_clean.csv"
OUTPUT_FILE = "app/data/processed/crimes_enriched.csv"

# =========================
# LOAD DATA
# =========================
print("Chargement des datasets")

df_crime = pd.read_csv(CRIME_FILE)
df_poverty = pd.read_csv(POVERTY_FILE)

# =========================
# FORMAT CLEANING
# =========================
df_crime["Code_departement"] = (
    df_crime["Code_departement"].astype(str).str.zfill(2)
)

df_poverty["Code_departement"] = (
    df_poverty["Code_departement"].astype(str).str.zfill(2)
)

# =========================
# MERGE
# =========================
print("Jointure crime ↔ pauvreté")

df_merged = df_crime.merge(
    df_poverty[
        [
            "Code_departement",
            "annee",
            "taux_pauvrete",
            "niveau_vie_median",
            "nb_menages_fiscaux",
            "population_fiscale",
        ]
    ],
    on=["Code_departement", "annee"],
    how="left"
)

# =========================
# DROP UNUSABLE ROWS
# =========================
before = len(df_merged)

df_clean = df_merged.dropna(subset=["taux_pauvrete"])

after = len(df_clean)

print(f"Lignes supprimées (sans pauvreté) : {before - after}")

# =========================
# SAVE
# =========================
df_clean.to_csv(OUTPUT_FILE, index=False)

print("Dataset enrichi final prêt")
print(f"Fichier : {OUTPUT_FILE}")
print(f"Lignes finales : {after}")
