import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]  # racine du projet

def run_step(description, script_path):
    print(f"\n🚀 {description}")
    print(f"➡️  python {script_path}")

    subprocess.run(
        [sys.executable, str(script_path)],
        check=True,
    )

if __name__ == "__main__":
    print("🧩 Lancement du pipeline de données SafeCity")

    run_step(
        "Téléchargement et nettoyage des données de criminalité",
        BASE_DIR / "app/services/fetchers/fetch_crime_data.py",
    )

    run_step(
        "Téléchargement et nettoyage des données de pauvreté",
        BASE_DIR / "app/services/fetchers/fetch_poverty_data.py",
    )

    run_step(
        "Téléchargement des données de départements",
        BASE_DIR / "app/services/fetchers/fetch.departements.py",
    )

    run_step(
        "Enrichissement criminalité + pauvreté",
        BASE_DIR / "app/services/fetchers/enrich_crime_with_poverty.py",
    )

    print("\n🎉 Pipeline terminé avec succès")
    print("👉 Lance maintenant : uv run streamlit run app/main.py")
