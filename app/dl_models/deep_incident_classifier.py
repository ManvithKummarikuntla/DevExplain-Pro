# app/dl_models/deep_incident_classifier.py

import os
import joblib
import json
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

MODEL_DIR = "models"

LSTM_MODEL_FILE = os.path.join(MODEL_DIR, "incident_lstm.keras")  # your actual file
TOKENIZER_FILE = os.path.join(MODEL_DIR, "incident_lstm_tokenizer.json")
LABEL_ENCODER_FILE = os.path.join(MODEL_DIR, "incident_lstm_label_encoder.pkl")

lstm_model = None
tokenizer = None
label_encoder = None


# ---------------------------------------------------------
# LOAD DEEP LEARNING COMPONENTS
# ---------------------------------------------------------
def load_lstm_components():
    global lstm_model, tokenizer, label_encoder

    if lstm_model is not None and tokenizer is not None:
        return

    print("[DL] Loading LSTM model...")
    lstm_model = load_model(LSTM_MODEL_FILE)

    print("[DL] Loading tokenizer...")
    # FIX: Load raw JSON string
    with open(TOKENIZER_FILE, "r", encoding="utf-8") as f:
        tok_json_str = f.read()

    from tensorflow.keras.preprocessing.text import tokenizer_from_json
    tokenizer_obj = tokenizer_from_json(tok_json_str)
    tokenizer = tokenizer_obj

    print("[DL] Loading label encoder...")
    label_encoder = joblib.load(LABEL_ENCODER_FILE)

    print("[DL] LSTM components loaded successfully!")


# ---------------------------------------------------------
# CLASSIFY ERROR USING LSTM MODEL
# ---------------------------------------------------------
def classify_incident_deep(text: str):
    global lstm_model, tokenizer, label_encoder

    if lstm_model is None or tokenizer is None:
        load_lstm_components()

    seq = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(seq, maxlen=200)

    prob = lstm_model.predict(padded, verbose=0)[0]
    label_idx = np.argmax(prob)
    confidence = float(prob[label_idx])

    label = label_encoder.inverse_transform([label_idx])[0]

    return label, confidence
