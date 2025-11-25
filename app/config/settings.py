"""
Global settings for DevExplain Pro (Version B – High Accuracy).
"""

# -----------------------------
# LLM SETTINGS
# -----------------------------
USE_LOCAL_LLM = False              # User enables via UI
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3.2:1b"
MAX_LOG_CHARS_FOR_LLM = 1500       # safety limit

# -----------------------------
# ML & DL MODELS
# -----------------------------
ML_MODEL_PATH = "models/error_classifier.joblib"
ML_VECTORIZER_PATH = "models/error_vectorizer.joblib"
ML_LABEL_ENCODER_PATH = "models/label_encoder.json"

DL_MODEL_PATH = "models/incident_lstm.keras"
DL_TOKENIZER_PATH = "models/incident_lstm_tokenizer.json"
DL_LABEL_ENCODER_PATH = "models/incident_lstm_label_encoder.pkl"

# -----------------------------
# LOGGING
# -----------------------------
MAX_LOG_PREVIEW = 600
