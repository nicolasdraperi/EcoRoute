# SafeCity — Analyse de la criminalité et de la pauvreté en France

## Description

**SafeCity** est une application de visualisation et d’analyse de données publiques visant à explorer les liens entre **criminalité** et **pauvreté** en France.\
Elle combine des **données Open Data officielles**, des **visualisations interactives** (cartes et graphiques) et un **assistant IA** pour aider à interpréter les tendances territoriales.

---

## Fonctionnalités

- Carte interactive de la France par département (taux de criminalité)
- Évolution temporelle nationale des indicateurs de criminalité
- Analyse de la pauvreté par département (top départements)
- Corrélation pauvreté ↔ criminalité
- Analyse automatique par IA des tendances statistiques
- Assistant IA pour répondre aux questions sur les données
- Pipeline automatisé de récupération, nettoyage et enrichissement des données

---

## Installation

### Prérequis

- Python **3.10 ou supérieur**
- `uv` installé

```bash
pip install uv
```

### Installation du projet

```bash
# Cloner le dépôt
git clone https://github.com/nicolasdraperi/safecity
cd safecity

# Installer les dépendances
uv sync
```

> Aucune variable d’environnement n’est nécessaire pour le pipeline de données.\
> L’IA repose sur **Mistral via Ollama** (configurable si besoin).

---

## Lancement

### Génération des données (si elles ne sont pas déjà présentes)

```bash
uv run python -m app.services.run_pipeline
```

Ce pipeline :

- télécharge les datasets Open Data
- nettoie les données
- enrichit la criminalité avec les indicateurs de pauvreté
- prépare les fichiers finaux pour l’interface

---

### Lancer l’application Streamlit

```bash
uv run streamlit run app/main.py
```

L’application est alors accessible depuis le navigateur.

---

## Sources de données

- **Criminalité (dataset principal)**\
  [https://www.data.gouv.fr/datasets/bases-statistiques-communale-departementale-et-regionale-de-la-delinquance-enregistree-par-la-police-et-la-gendarmerie-nationales/](https://www.data.gouv.fr/datasets/bases-statistiques-communale-departementale-et-regionale-de-la-delinquance-enregistree-par-la-police-et-la-gendarmerie-nationales/)\
  *Données officielles du SSMSI (Ministère de l’Intérieur).*

- **Pauvreté (enrichissement)**\
  [https://www.data.gouv.fr/datasets/revenus-et-pauvrete-des-menages-aux-niveaux-national-et-local-revenus-localises-sociaux-et-fiscaux/](https://www.data.gouv.fr/datasets/revenus-et-pauvrete-des-menages-aux-niveaux-national-et-local-revenus-localises-sociaux-et-fiscaux/)\
  *Indicateurs de revenus et de pauvreté par territoire (INSEE).*

- **Départements (carte)**\
  [http://france-geojson.gregoiredavid.fr/repo/departements.geojson](http://france-geojson.gregoiredavid.fr/repo/departements.geojson)\
  *Contours géographiques des départements français.*

---

## Équipe

- **Nicolas Draperi** — Chef d’équipe & Data Analyst
- **Nail Benamer** — Développeur IA
- **Hugo Khaled** — Développeur Streamlit & Data Analyst

---

## Licence

MIT

