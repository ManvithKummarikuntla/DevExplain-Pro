# app/dl_models/tf_idf_classifier.py

"""
TF-IDF + Logistic Regression classifier
Used as the classical ML fallback after rule engine.
"""

import joblib
import os
import re
from pathlib import Path


MODEL_PATH = "models/tfidf_classifier.joblib"
VECTORIZER_PATH = "models/tfidf_vectorizer.joblib"
LABEL_ENCODER_PATH = "models/tfidf_label_encoder.joblib"


class TFIDFClassifier:
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.encoder = None

        if (
            Path(MODEL_PATH).exists() and
            Path(VECTORIZER_PATH).exists() and
            Path(LABEL_ENCODER_PATH).exists()
        ):
            self._load()
        else:
            print("[WARN] TF-IDF model not found — ML fallback disabled.")

    def _load(self):
        self.model = joblib.load(MODEL_PATH)
        self.vectorizer = joblib.load(VECTORIZER_PATH)
        self.encoder = joblib.load(LABEL_ENCODER_PATH)
        print("[INFO] Loaded TF-IDF classifier.")

    # -----------------------------
    # CLEANING FOR CONSISTENCY
    # -----------------------------
    def _clean(self, text: str):
        text = text.lower()
        text = re.sub(r"[^a-z0-9:/._\- ]+", " ", text)
        return text

    # -----------------------------
    # MAIN PREDICTION FUNCTION
    # -----------------------------
    def predict(self, text: str):
        if self.model is None:
            return None, 0.0

        cleaned = self._clean(text)
        vec = self.vectorizer.transform([cleaned])
        raw_pred = self.model.predict(vec)[0]
        conf = max(self.model.predict_proba(vec)[0])

        label = self.encoder.inverse_transform([raw_pred])[0]
        return label, float(conf)
