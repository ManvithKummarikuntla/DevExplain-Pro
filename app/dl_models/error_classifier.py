# app/dl_models/error_classifier.py
"""
Classical ML Error Classifier
-----------------------------
- TF-IDF + Logistic Regression
- Loads model, vectorizer, and label encoder
- Pure offline inference
"""

import joblib
from pathlib import Path

MODEL_PATH = Path("app/dl_models/ml_error_classifier.joblib")
VECTORIZER_PATH = Path("app/dl_models/tfidf_vectorizer.joblib")
LABEL_ENCODER_PATH = Path("app/dl_models/label_encoder.joblib")


class MLErrorClassifier:

    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.encoder = None

        if MODEL_PATH.exists() and VECTORIZER_PATH.exists() and LABEL_ENCODER_PATH.exists():
            self.model = joblib.load(MODEL_PATH)
            self.vectorizer = joblib.load(VECTORIZER_PATH)
            self.encoder = joblib.load(LABEL_ENCODER_PATH)
        else:
            print("[WARN] ML model files missing — using fallback classifier.")

    def predict(self, text: str):
        """
        Returns: (label: str, confidence: float)
        """
        if not self.model:
            return "Unknown", 0.30

        X = self.vectorizer.transform([text])
        proba = self.model.predict_proba(X)[0]
        idx = proba.argmax()

        label = self.encoder.inverse_transform([idx])[0]
        confidence = float(proba[idx])

        return label, confidence
