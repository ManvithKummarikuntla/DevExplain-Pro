# app/dl_models/ml_error_classifier.py

"""
Classical ML classifier for error type prediction.
Uses:
 - TF-IDF Vectorizer
 - Logistic Regression classifier
 - Label Encoder
"""

import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "ml_error_classifier.joblib"
VECTORIZER_PATH = BASE_DIR / "tfidf_vectorizer.joblib"
LABEL_ENCODER_PATH = BASE_DIR / "label_encoder.joblib"

# Global loaded models
_model = None
_vectorizer = None
_label_encoder = None


def _load_components():
    """Load ML model, vectorizer, and label encoder only once."""
    global _model, _vectorizer, _label_encoder

    if _model is None:
        if MODEL_PATH.exists():
            _model = joblib.load(MODEL_PATH)

    if _vectorizer is None:
        if VECTORIZER_PATH.exists():
            _vectorizer = joblib.load(VECTORIZER_PATH)

    if _label_encoder is None:
        if LABEL_ENCODER_PATH.exists():
            _label_encoder = joblib.load(LABEL_ENCODER_PATH)


def classify_error(log_text: str):
    """
    Returns:
        label: str
        confidence: float
    """
    _load_components()

    if _model is None or _vectorizer is None or _label_encoder is None:
        return None, 0.0

    X = _vectorizer.transform([log_text])
    probs = _model.predict_proba(X)[0]
    pred_index = probs.argmax()
    pred_label = _label_encoder.inverse_transform([pred_index])[0]
    confidence = float(probs[pred_index])

    return pred_label, confidence
