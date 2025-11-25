# app/dl_models/train_lstm_classifier.py

import pandas as pd
import numpy as np
import os
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping
import pickle
from sklearn.preprocessing import LabelEncoder

DATA_PATH = "data/all_incidents_merged.csv"
MODEL_PATH = "models/incident_lstm.keras"
TOKENIZER_PATH = "models/incident_lstm_tokenizer.json"
LABEL_ENCODER_PATH = "models/incident_lstm_label_encoder.pkl"


def load_dataset():
    print(f"📥 Loading dataset → {DATA_PATH}")
    df = pd.read_csv(DATA_PATH)

    # Accept multiple column styles
    if "text" in df.columns:
        texts = df["text"].astype(str).tolist()
    elif "raw_log" in df.columns:
        texts = df["raw_log"].astype(str).tolist()
    else:
        raise ValueError("Dataset needs a 'text' or 'raw_log' column!")

    if "label" in df.columns:
        labels = df["label"].astype(str).tolist()
    elif "error_type" in df.columns:
        labels = df["error_type"].astype(str).tolist()
    else:
        raise ValueError("Dataset needs a 'label' or 'error_type' column!")

    return texts, labels


def main():
    texts, labels = load_dataset()

    # 🔤 Tokenizer
    tokenizer = Tokenizer(num_words=30000, oov_token="<UNK>")
    tokenizer.fit_on_texts(texts)

    sequences = tokenizer.texts_to_sequences(texts)
    padded = pad_sequences(sequences, maxlen=300, padding="post")

    # 🔖 Encode labels
    encoder = LabelEncoder()
    y = encoder.fit_transform(labels)

    vocab_size = len(tokenizer.word_index) + 1

    # 🧠 LSTM model
    model = Sequential([
        Embedding(vocab_size, 128, input_length=300),
        LSTM(128, return_sequences=False),
        Dropout(0.3),
        Dense(64, activation="relu"),
        Dense(len(set(labels)), activation="softmax")
    ])

    model.compile(optimizer="adam",
                  loss="sparse_categorical_crossentropy",
                  metrics=["accuracy"])

    # Train
    es = EarlyStopping(monitor="val_loss", patience=3, restore_best_weights=True)

    history = model.fit(
        padded,
        y,
        validation_split=0.1,
        epochs=6,
        batch_size=32,
        callbacks=[es]
    )

    # Save model
    print(f"💾 Saving model → {MODEL_PATH}")
    model.save(MODEL_PATH)

    print("💾 Saving tokenizer...")
    with open(TOKENIZER_PATH, "w") as f:
        f.write(tokenizer.to_json())

    print("💾 Saving label encoder...")
    with open(LABEL_ENCODER_PATH, "wb") as f:
        pickle.dump(encoder, f)

    print("✅ LSTM training complete!")


if __name__ == "__main__":
    main()
