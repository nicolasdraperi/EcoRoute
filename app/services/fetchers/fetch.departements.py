import os
import requests

RAW_DIR = "app/data/raw"
OUTPUT_FILE = os.path.join(RAW_DIR, "departements.geojson")

URL = "https://france-geojson.gregoiredavid.fr/repo/departements.geojson"


def main():
    os.makedirs(RAW_DIR, exist_ok=True)

    print("📥 Téléchargement du GeoJSON des départements français...")
    response = requests.get(URL)
    response.raise_for_status()

    with open(OUTPUT_FILE, "wb") as f:
        f.write(response.content)

    print(f"Départements sauvegardés → {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
