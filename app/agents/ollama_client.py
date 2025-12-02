# app/agents/ollama_client.py

"""
Local LLM client for DevExplain Pro (FINAL FIX)
"""

import requests
from app.config import settings


def call_ollama(text: str, label: str, stage: str) -> str:
    """
    Calls local Ollama safely.
    Supports both response formats:
        {"response": "..."}
        {"output": "..."}
    """
    url = f"{settings.OLLAMA_BASE_URL}/api/generate"

    prompt = (
        "You are a CI/CD debugging assistant. "
        "Return ONLY ONE fix command or step. No explanation.\n\n"
        f"Error Type: {label}\n"
        f"Stage: {stage}\n\n"
        f"Logs:\n{text[:settings.MAX_LOG_CHARS_FOR_LLM]}\n"
    )

    try:
        payload = {
            "model": settings.OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }

        r = requests.post(url, json=payload, timeout=10)

        if r.status_code != 200:
            return None

        data = r.json()

        # NEW: support both output formats
        if "response" in data:
            return data["response"].strip()

        if "output" in data:
            return data["output"].strip()

        return None

    except Exception as e:
        print("[Ollama Error]", e)
        return None
