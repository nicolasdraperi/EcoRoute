import pandas as pd
import os

# =========================
# CONFIG
# =========================

DATA_URL = "https://www.data.gouv.fr/api/1/datasets/r/93438d99-b493-499c-b39f-7de46fa58669" 
RAW_PATH = "app/data/raw/crimes_departement.csv"
PROCESSED_PATH = "app/data/processed/crimes_clean.csv"

USEFUL_COLUMNS = [
    "Code_departement",
    "Code_region",
    "annee",
    "indicateur",
    "unite_de_compte",
    "nombre",
    "taux_pour_mille",
    "insee_pop",
    "insee_pop_millesime",
    "insee_log",
    "insee_log_millesime"
]

# =========================
# 1. DOWNLOAD RAW DATA
# =========================

os.makedirs("app/data/raw", exist_ok=True)
os.makedirs("app/data/processed", exist_ok=True)

print("📥 Téléchargement du dataset brut...")
df_raw = pd.read_csv(DATA_URL, sep=";")

df_raw.to_csv(RAW_PATH, index=False)
print(f"Dataset brut sauvegardé dans {RAW_PATH}")

# =========================
# 2. CLEANING
# =========================

print("Nettoyage du dataset...")

df = df_raw[USEFUL_COLUMNS].copy()

# Nettoyage basique
df = df.dropna(subset=["Code_departement", "annee", "indicateur"])
df["Code_departement"] = df["Code_departement"].astype(str).str.zfill(2)
df["annee"] = df["annee"].astype(int)

# =========================
# 3. SAVE PROCESSED DATA
# =========================

df.to_csv(PROCESSED_PATH, index=False)
print(f"Dataset nettoyé sauvegardé dans {PROCESSED_PATH}")
