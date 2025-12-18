from litellm import completion

OLLAMA_MODEL = "ollama/mistral"

def ask_llm(prompt: str) -> str:
    """
    Envoie un prompt au modèle Mistral via Ollama
    et retourne la réponse texte.
    """
    response = completion(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
    )

    return response["choices"][0]["message"]["content"]
