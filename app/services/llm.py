from typing import List, Dict, Any
import json
from litellm import completion

from app.config import llm_config


def to_json_safe(obj):
    if isinstance(obj, dict):
        return {k: to_json_safe(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [to_json_safe(v) for v in obj]
    if hasattr(obj, "item"):  # numpy scalar
        return obj.item()
    return obj


def _call_llm(
    messages: List[Dict[str, str]],
    model: str | None = None,
    temperature: float | None = None,
    max_tokens: int | None = None,
) -> str:
    """
    Appel générique à LiteLLM (backend Ollama).
    """
    model = model or llm_config.default_model
    temperature = temperature if temperature is not None else llm_config.temperature
    max_tokens = max_tokens or llm_config.max_tokens

    resp = completion(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        api_base=llm_config.api_base,  # important pour Ollama local
    )
    return resp.choices[0].message["content"]


# 1) 🔍 Analyse des tendances
def analyse_tendances(territory_name: str, summary_stats: Dict[str, Any]) -> str:
    """
    summary_stats : dict avec les stats déjà calculées pour un territoire.
    """
    system = {
        "role": "system",
        "content": (
            "Tu es un data analyst spécialisé en statistiques publiques françaises. "
            "Tu expliques les tendances de façon claire, pédagogique, en français, "
            "sans inventer de chiffres au-delà de ceux fournis."
        ),
    }

    user = {
        "role": "user",
        "content": (
            f"Voici des statistiques sur la délinquance et les revenus pour {territory_name}.\n\n"
            f"Données JSON :\n```json\n{json.dumps(summary_stats, ensure_ascii=False)}\n```\n\n"
            "Analyse les tendances principales, les éventuelles anomalies, et fais un résumé "
            "en 2-3 paragraphes, en restant factuel."
        ),
    }

    return _call_llm([system, user])


# 2) 🧾 Génération de rapport
def rapport_territoire(territory_name: str, full_context: Dict[str, Any]) -> str:
    """
    full_context : dict plus complet (comparaisons, rang national, etc.)
    """
    system = {
        "role": "system",
        "content": (
            "Tu rédiges un rapport synthétique pour des décideurs publics. "
            "Le ton est neutre, factuel, structuré avec des titres et des listes à puces."
        ),
    }

    user = {
        "role": "user",
        "content": (
            f"Génère un court rapport sur la délinquance et les revenus pour {territory_name}.\n\n"
            f"Contexte (JSON) :\n```json\n{json.dumps(full_context, ensure_ascii=False)}\n```\n\n"
            "Structure attendue :\n"
            "1. Contexte général\n"
            "2. Niveau de délinquance (par habitant)\n"
            "3. Niveau de revenu/pauvreté\n"
            "4. Points saillants\n"
            "5. Limites de l'analyse"
        ),
    }

    # on utilise un 2e modèle pour respecter la contrainte 'au moins 2 modèles'
    return _call_llm([system, user], model=llm_config.alt_model)


# 3) ⚖️ Comparaison de deux territoires
def comparaison_territoires(
    territory_a: str,
    territory_b: str,
    summary_a: Dict[str, Any],
    summary_b: Dict[str, Any],
) -> str:
    system = {
        "role": "system",
        "content": (
            "Tu compares deux territoires français sur la base de statistiques "
            "de délinquance et de revenus. Tu expliques les différences clairement "
            "et évites d'affirmer des liens de causalité forts."
        ),
    }

    user = {
        "role": "user",
        "content": (
            f"Compare ces deux territoires : {territory_a} et {territory_b}.\n\n"
            f"Données {territory_a} :\n```json\n{json.dumps(summary_a, ensure_ascii=False)}\n```\n\n"
            f"Données {territory_b} :\n```json\n{json.dumps(summary_b, ensure_ascii=False)}\n```\n\n"
            "Explique les différences principales sur :\n"
            "- le niveau global de délinquance par habitant\n"
            "- les types de délits dominants\n"
            "- le niveau de revenu/pauvreté\n"
            "Conclue avec 3 bullet points de synthèse."
        ),
    }

    return _call_llm([system, user])


# 4) 💬 Chatbot stats
def chatbot_stats(question: str, context: Dict[str, Any]) -> str:
    system = {
        "role": "system",
        "content": (
            "Tu es un assistant qui répond aux questions sur des statistiques "
            "de délinquance et de revenus. Tu restes strictement dans le périmètre "
            "des données fournies et tu indiques quand une info manque."
        ),
    }

    safe_context = to_json_safe(context)

    user = {
        "role": "user",
        "content": (
            f"Question de l'utilisateur : {question}\n\n"
            f"Contexte de données (JSON) :\n"
            f"```json\n{json.dumps(safe_context, ensure_ascii=False)}\n```\n\n"
            "Réponds en français, de manière concise et compréhensible."
        ),
    }

    return _call_llm([system, user])
