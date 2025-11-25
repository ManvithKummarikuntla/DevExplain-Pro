# app/dl_models/lstm_classifier.py

import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import json
import pickle

MODEL_PATH = "models/incident_lstm.keras"
TOKENIZER_PATH = "models/incident_lstm_tokenizer.json"
LABEL_ENCODER_PATH = "models/incident_lstm_label_encoder.pkl"


class DeepIncidentClassifier:

    def __init__(self):
        print("[LSTM] Loading deep classifier...")
        self.model = load_model(MODEL_PATH)

        # Load tokenizer
        with open(TOKENIZER_PATH, "r") as f:
            tokenizer_json = f.read()
        self.tokenizer = json.loads(tokenizer_json)
        self._build_tokenizer()

        # Load label encoder
        with open(LABEL_ENCODER_PATH, "rb") as f:
            self.encoder = pickle.load(f)

    def _build_tokenizer(self):
        from tensorflow.keras.preprocessing.text import tokenizer_from_json
        self.tokenizer = tokenizer_from_json(self.tokenizer)

    def predict(self, text: str):
        seq = self.tokenizer.texts_to_sequences([text])
        padded = pad_sequences(seq, maxlen=300, padding="post")

        preds = self.model.predict(padded)[0]
        idx = np.argmax(preds)
        label = self.encoder.inverse_transform([idx])[0]
        conf = float(preds[idx])

        return label, conf
