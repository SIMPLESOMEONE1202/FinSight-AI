# 📈 FinSight AI

FinSight AI is an AI-powered Financial & Crypto Document Intelligence Platform that analyzes financial news, reports, and PDFs using Natural Language Processing and Transformer-based models.

---

## 🚀 Features

### 📊 Financial Sentiment Analysis

* Predicts Positive, Negative, or Neutral sentiment
* Uses a custom fine-tuned FinBERT model (FinSightBERT)

### 📄 PDF Analysis

* Upload financial reports, whitepapers, or news PDFs
* Automatic text extraction

### 📝 Document Summarization

* Generates concise summaries from lengthy documents

### 🔑 Keyword Extraction

* Identifies important financial and crypto-related topics

### 🏷 Named Entity Recognition (NER)

* Detects organizations, companies, people, and financial entities

### 🌐 Interactive Web Interface

* Built using Streamlit

---

## 🛠 Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### Machine Learning

* FinBERT
* PyTorch
* Transformers

### NLP

* spaCy
* YAKE
* PyMuPDF

---

## 📂 Project Structure

```text
FinSight-AI/

backend/
├── predict.py
├── pdf_utils.py
├── summarizer.py
├── keywords.py
├── entities.py

frontend/
├── streamlit_app.py

models/
├── FinSightBERT/

datasets/

docs/

notebooks/
```

---

## 🎯 Model Evolution

### Version 1

TF-IDF + Logistic Regression

### Version 2

Pretrained FinBERT

### Version 3

FinSightBERT (Custom Fine-Tuned)

Training Dataset:

* 5,842 Financial News Samples

Performance:

* Accuracy: 78%
* Weighted F1 Score: 0.78

---

## ▶️ Run Locally

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Application

```bash
streamlit run frontend/streamlit_app.py
```

---

## Future Improvements

* Risk Analysis Engine
* Crypto Whitepaper Intelligence
* Portfolio Impact Analysis
* Retrieval-Augmented Generation (RAG)
* Multi-document Financial Research

---

## Author

Rudra Raj

Built as a portfolio project focused on Financial NLP, Document Intelligence, and Transformer-based AI systems.
