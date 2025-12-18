import os
from dataclasses import dataclass

@dataclass
class LLMConfig:
    # URL du serveur Ollama local
    api_base: str = os.getenv("LLM_API_BASE", "http://localhost:11434")

    # Modèle principal = phi3 local
    # Vérifie le nom exact dans `ollama list` (ex : "phi3:latest")
    default_model: str = os.getenv("LLM_DEFAULT_MODEL", "ollama/mistral")

    # Deuxième modèle (pour comparaison, rapport, etc.)
    alt_model: str = os.getenv("LLM_ALT_MODEL", "ollama/mistral")

    temperature: float = float(os.getenv("LLM_TEMPERATURE", "0.3"))
    max_tokens: int = int(os.getenv("LLM_MAX_TOKENS", "800"))

llm_config = LLMConfig()
