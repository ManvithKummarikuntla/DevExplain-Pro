# app/config/settings.py

USE_LOCAL_LLM = False   # default OFF

# Use FAST SMALL MODEL (works on your system)
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3.2:1b"

# log limit for LLM
MAX_LOG_CHARS_FOR_LLM = 1200


def set_llm_mode(flag: bool):
    global USE_LOCAL_LLM
    USE_LOCAL_LLM = bool(flag)
    print(f"[Settings] USE_LOCAL_LLM set to {USE_LOCAL_LLM}")
