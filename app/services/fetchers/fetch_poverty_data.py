import os
import requests
import zipfile
import pandas as pd
from io import BytesIO

# =========================
# CONFIG
# =========================
RAW_DIR = "app/data/raw/poverty"
PROCESSED_FILE = "app/data/processed/poverty_clean.csv"

URLS = [
    "https://www.insee.fr/fr/statistiques/fichier/3560121/filo-revenu-pauvrete-menage-2015.zip",
    "https://www.insee.fr/fr/statistiques/fichier/4190004/filosofi-revenu-pauvrete-menage-2016.zip",
    "https://www.insee.fr/fr/statistiques/fichier/4507225/base-filosofi-2017_XLSX.zip",
]

os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs("app/data/processed", exist_ok=True)

# =========================
# UTILS
# =========================
def extract_year(name: str) -> int | None:
    for y in ["2015", "2016", "2017"]:
        if y in name:
            return int(y)
    return None


COLUMN_MAPPING = {
    2015: {
        "TP6015": "taux_pauvrete",
        "MED15": "niveau_vie_median",
        "NBMENFISC15": "nb_menages_fiscaux",
        "NBPERSMENFISC15": "population_fiscale",
    },
    2016: {
        "TP6016": "taux_pauvrete",
        "MED16": "niveau_vie_median",
        "NBMENFISC16": "nb_menages_fiscaux",
        "NBPERSMENFISC16": "population_fiscale",
    },
    2017: {
        "TP6017": "taux_pauvrete",
        "MED17": "niveau_vie_median",
        "NBMENFISC17": "nb_menages_fiscaux",
        "NBPERSMENFISC17": "population_fiscale",
    },
}

# =========================
# MAIN PIPELINE
# =========================
dfs_all = []

for url in URLS:
    print(f"Téléchargement : {url}")
    r = requests.get(url)
    r.raise_for_status()

    with zipfile.ZipFile(BytesIO(r.content)) as z:
        z.extractall(RAW_DIR)

        for fname in z.namelist():
            if not fname.endswith((".xls", ".xlsx")):
                continue

            year = extract_year(fname)
            if year not in COLUMN_MAPPING:
                print(f"Année non gérée pour {fname}, ignoré")
                continue

            path = os.path.join(RAW_DIR, fname)
            print(f"Lecture : {fname} ({year})")

            df = pd.read_excel(
                path,
                sheet_name="DEP",
                skiprows=5
            )

            # Colonnes communes
            cols_base = ["CODGEO", "LIBGEO"]
            cols_year = list(COLUMN_MAPPING[year].keys())

            df_clean = df[cols_base + cols_year].copy()

            # Rename colonnes
            df_clean = df_clean.rename(
                columns={
                    "CODGEO": "Code_departement",
                    "LIBGEO": "Libelle_departement",
                    **COLUMN_MAPPING[year],
                }
            )

            # Ajout année
            df_clean["annee"] = year

            # Nettoyage types
            df_clean["Code_departement"] = (
                df_clean["Code_departement"]
                .astype(str)
                .str.zfill(2)
            )

            dfs_all.append(df_clean)

# =========================
# CONCAT & SAVE
# =========================
df_final = pd.concat(dfs_all, ignore_index=True)
df_final = df_final.sort_values(["Code_departement", "annee"])

df_final.to_csv(PROCESSED_FILE, index=False)

print("Pipeline pauvreté terminé")
print(f"Fichier final : {PROCESSED_FILE}")
print(f"Lignes totales : {len(df_final)}")
