# app/dl_models/train_ml_classifier.py
"""
Train classical ML classifier:
 - TF-IDF vectorizer
 - Logistic Regression
 - LabelEncoder
Dataset must contain columns:
    raw_log   (text)
    error_type (label)
"""

import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

DATA_PATH = "data/all_incidents_merged.csv"

OUT_MODEL = "app/dl_models/ml_error_classifier.joblib"
OUT_VEC = "app/dl_models/tfidf_vectorizer.joblib"
OUT_LABELS = "app/dl_models/label_encoder.joblib"


def load_dataset():
    print(f"📥 Loading dataset → {DATA_PATH}")
    df = pd.read_csv(DATA_PATH)

    df.dropna(subset=["raw_log", "error_type"], inplace=True)
    df["raw_log"] = df["raw_log"].astype(str)

    return df["raw_log"].tolist(), df["error_type"].tolist()


def train():
    texts, labels = load_dataset()

    print("🔤 Vectorizing text...")
    vectorizer = TfidfVectorizer(
        max_features=50000,
        ngram_range=(1, 2),
        min_df=2
    )
    X = vectorizer.fit_transform(texts)

    print("🔖 Encoding labels...")
    encoder = LabelEncoder()
    y = encoder.fit_transform(labels)

    print("🧠 Training Logistic Regression classifier...")
    clf = LogisticRegression(
        max_iter=600,
        n_jobs=-1,
        solver="lbfgs"
    )
    clf.fit(X, y)

    print("💾 Saving model files...")
    joblib.dump(clf, OUT_MODEL)
    joblib.dump(vectorizer, OUT_VEC)
    joblib.dump(encoder, OUT_LABELS)

    print("✅ Training completed!")
    print("Saved:")
    print("  -", OUT_MODEL)
    print("  -", OUT_VEC)
    print("  -", OUT_LABELS)


if __name__ == "__main__":
    train()
