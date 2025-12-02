# app/dl_models/ml_error_classifier.py

import joblib
import os

MODEL_DIR = os.path.join("app", "dl_models")   # FIXED PATH

ML_MODEL_FILE = os.path.join(MODEL_DIR, "ml_error_classifier.joblib")
TFIDF_FILE = os.path.join(MODEL_DIR, "tfidf_vectorizer.joblib")
LABEL_ENCODER_FILE = os.path.join(MODEL_DIR, "label_encoder.joblib")

ml_model = None
tfidf_vectorizer = None
label_encoder = None


def load_ml_components():
    global ml_model, tfidf_vectorizer, label_encoder

    if ml_model is not None and tfidf_vectorizer is not None:
        return

    print("[ML] Loading TF-IDF vectorizer...")
    tfidf_vectorizer = joblib.load(TFIDF_FILE)

    print("[ML] Loading ML classifier...")
    ml_model = joblib.load(ML_MODEL_FILE)

    print("[ML] Loading label encoder...")
    label_encoder = joblib.load(LABEL_ENCODER_FILE)

    print("[ML] ML classifier loaded successfully!")


def classify_error(text: str):
    global ml_model, tfidf_vectorizer, label_encoder

    if ml_model is None or tfidf_vectorizer is None:
        load_ml_components()

    X = tfidf_vectorizer.transform([text])
    prob = ml_model.predict_proba(X)[0]

    idx = prob.argmax()
    confidence = float(prob[idx])

    label = label_encoder.inverse_transform([idx])[0]
    return label, confidence
