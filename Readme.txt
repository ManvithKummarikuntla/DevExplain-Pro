# DevExplain Pro – Offline Multi-Agent GenAI CI/CD Debugging System

DevExplain Pro is an **offline, secure, multi-agent GenAI framework** designed to
analyze CI/CD pipeline logs, classify errors, diagnose failures, and generate
actionable fixes using:

- **Rule-Engine Taxonomy**
- **Machine Learning Error Classifier (TF-IDF + Logistic Regression)**
- **Deep Learning LSTM Classifier**
- **Generative Fixer Agent (optional Local LLM via Ollama)**
- **Security Policy & Secret Redaction**
- **Sandbox Command Validator**
- **Multi-Agent Pipeline (Analyzer → Fixer → Reviewer)**
- **Desktop UI (Tkinter)**

This system works **fully offline**, optionally enhanced with local LLMs.

---

## 📦 Project Structure

DevExplain_Pro/
│
├── app/
│ ├── agents/
│ │ ├── analyzer_agent.py
│ │ ├── fixer_agent.py
│ │ ├── reviewer_agent.py
│ │ └── ollama_client.py (optional)
│ │
│ ├── core/
│ │ └── pipeline.py
│ │
│ ├── dl_models/
│ │ ├── train_ml_classifier.py
│ │ ├── train_lstm_classifier.py
│ │ ├── ml_error_classifier.py
│ │ └── deep_incident_classifier.py
│ │
│ ├── rules/
│ │ ├── error_rules.py
│ │ └── fix_rules.py
│ │
│ ├── security/
│ │ ├── sanitizer.py
│ │ ├── secret_redactor.py
│ │ ├── policy_checker.py
│ │ └── sandbox.py
│ │
│ ├── config/
│ │ └── settings.py
│ │
│ └── desktop_ui.py
│
├── data/
│ └── all_incidents_merged.csv
│
├── models/
│ ├── ml_error_classifier.joblib
│ ├── tfidf_vectorizer.joblib
│ ├── label_encoder.joblib
│ ├── incident_lstm.keras
│ ├── incident_lstm_tokenizer.json
│ └── incident_lstm_label_encoder.pkl
│
├── requirements.txt
└── README.md


---

## 🧠 How DevExplain Pro Works

### 1️⃣ **Input → Sanitizer**
- Removes ANSI noise
- Blocks prompt injection
- Deletes control characters
- Normalizes logs

### 2️⃣ **Secret Redactor**
Before logs reach any ML/DL/LLM:
- Removes passwords, API keys, tokens, AWS secrets

### 3️⃣ **Policy Checker**
Flags:
- Dangerous commands  
- Forbidden keywords  
- Security violations  

### 4️⃣ **Rule Engine**
Fastest & highest-precision detector  
(Determines error type via taxonomy patterns)

### 5️⃣ **Machine Learning Classifier**
TF-IDF + Logistic Regression  
Predicts 12 customizable error categories.

### 6️⃣ **Deep LSTM Classifier**
Deep contextual classification using sequential learning.

### 7️⃣ **Fusion Layer**
Chooses final label using:
RULES → highest
DL model
ML model

### 8️⃣ **Analyzer Agent (GenAI Reasoning)**
Extracts:
- Findings  
- Pipeline stage  
- Symptoms  

### 9️⃣ **Fixer Agent (GenAI Generative Output)**
- Rule-based fixes  
- Context fixes  
- Stage-aware fixes  
- Optional *generative LLM fixes* using Ollama

### 🔟 **Reviewer Agent**
Validates:
- correctness  
- safety  
- alignment with logs  

---

## 🖥 Desktop UI (Tkinter)

- Paste logs  
- Click *Analyze Logs*  
- Optionally enable Local LLM mode (Ollama)  
- Instant multi-agent debugging pipeline  

---

## 🧪 Training

### Train ML classifier:
python app/dl_models/train_ml_classifier.py

### Train LSTM classifier:
python app/dl_models/train_lstm_classifier.py


Models are saved automatically in `/models`.

---

## 🚀 Running the App

set PYTHONPATH=.
python app/desktop_ui.py


---

# 🛠 Building the EXE (PyInstaller)

## Install PyInstaller:
pip install pyinstaller


## Build the EXE:

Run this from the root:
pyinstaller --noconsole --onefile --add-data "models;models" --add-data "app;app" app/desktop_ui.py

### If you need icon:
pyinstaller --onefile --noconsole --icon=icon.ico --add-data "models;models" --add-data "app;app" app/desktop_ui.py

The EXE will appear in:
dist/desktop_ui.exe

### ⚠ Important:
TensorFlow is heavy.

If EXE becomes too large → I can give you a **TensorFlow-lite** or **ONNX** version.  
Tell me if you want that.

---

# ✔ requirements.txt (FINAL)

Use this exact file:

numpy
pandas
scikit-learn
tensorflow
joblib
tk
jsonschema
pyyaml
regex