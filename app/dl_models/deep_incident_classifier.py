# app/dl_models/deep_incident_classifier.py

"""
Deep Incident Classifier (LSTM)
- Loads TensorFlow LSTM model
- Loads tokenizer
- Loads label encoder
- Performs deep classification
"""

import numpy as np
import json
import pickle
from pathlib import Path
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.preprocessing.text import tokenizer_from_json

# -----------------------------
# File paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent.parent / "models"

MODEL_PATH = BASE_DIR / "incident_lstm.keras"
TOKENIZER_PATH = BASE_DIR / "incident_lstm_tokenizer.json"
LABEL_ENCODER_PATH = BASE_DIR / "incident_lstm_label_encoder.pkl"

# Globals (loaded only once)
_lstm_model = None
_tokenizer = None
_label_encoder = None


# --------------------------------------------
# Load TensorFlow model, tokenizer, label encoder
# --------------------------------------------
def _load_deep_components():
    global _lstm_model, _tokenizer, _label_encoder

    # Load model
    if _lstm_model is None and MODEL_PATH.exists():
        print("[INFO] Loading LSTM model...")
        _lstm_model = load_model(str(MODEL_PATH))

    # Load tokenizer (IMPORTANT FIX: must pass JSON string)
    if _tokenizer is None and TOKENIZER_PATH.exists():
        print("[INFO] Loading tokenizer...")
        with open(TOKENIZER_PATH, "r") as f:
            data = json.load(f)           # dict

        _tokenizer = tokenizer_from_json(json.dumps(data))   # FIXED

    # Load label encoder
    if _label_encoder is None and LABEL_ENCODER_PATH.exists():
        print("[INFO] Loading label encoder...")
        with open(LABEL_ENCODER_PATH, "rb") as f:
            _label_encoder = pickle.load(f)


# --------------------------------------------
# Deep classification
# --------------------------------------------
def classify_incident_deep(text: str):
    """
    Returns:
        label: str or None
        confidence: float
    """

    _load_deep_components()

    # If deep components missing → return none
    if _lstm_model is None or _tokenizer is None or _label_encoder is None:
        return None, 0.0

    # Convert text → padded sequence
    seq = _tokenizer.texts_to_sequences([text])
    seq = pad_sequences(seq, maxlen=200)

    # Predict probabilities
    preds = _lstm_model.predict(seq)[0]

    idx = int(np.argmax(preds))
    label = _label_encoder.inverse_transform([idx])[0]
    confidence = float(preds[idx])

    return label, confidence
