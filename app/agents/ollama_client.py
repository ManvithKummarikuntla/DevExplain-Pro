# app/agents/ollama_client.py

"""
Optional Local LLM client for DevExplain Pro.
This safely calls a local Ollama server ONLY when:
    settings.USE_LOCAL_LLM == True

We always:
    ✓ Send sanitized text
    ✓ Limit log length
    ✓ Include zero secrets
"""

import requests
from app.config import settings


def call_ollama(text: str, label: str, stage: str) -> str:
    """
    Calls the local Ollama model (if running) and returns a suggested fix.
    Returns None if anything fails.
    """

    url = f"{settings.OLLAMA_BASE_URL}/api/generate"

    prompt = (
        "You are a CI/CD debugging assistant. "
        "Give one safe, practical fix for the issue.\n\n"
        f"Error type: {label}\n"
        f"Pipeline stage: {stage}\n\n"
        f"Log snippet:\n{text[:settings.MAX_LOG_CHARS_FOR_LLM]}\n\n"
        "Respond with only the fix, no explanation."
    )

    try:
        payload = {
            "model": settings.OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }

        r = requests.post(url, json=payload, timeout=6)
        if r.status_code != 200:
            return None

        data = r.json()
        return data.get("response", "").strip()

    except Exception:
        # silently fail — pipeline still works
        return None
