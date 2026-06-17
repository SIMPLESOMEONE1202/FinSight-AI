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
# System Architecture & Diagrams

This section documents FinSight AI's architecture across four diagrams: the high-level system overview, the document processing pipeline, the model evolution story, and the project structure. All diagrams are written in [Mermaid](https://mermaid.js.org/) syntax, which GitHub renders natively — no extra setup needed once pasted into `README.md`.

---

## 🏗️ System Architecture

```mermaid
graph TB
    subgraph Client["👤 User"]
        Browser["Browser<br/>(Upload PDF / Paste Text)"]
    end

    subgraph App["FinSight AI — Single Streamlit Process"]
        direction TB
        UI["frontend/streamlit_app.py<br/>Interactive Web Interface"]

        subgraph Backend["backend/"]
            PDFUtils["pdf_utils.py<br/>(PyMuPDF Text Extraction)"]
            Predict["predict.py<br/>(Sentiment Inference)"]
            Summarizer["summarizer.py<br/>(Document Summarization)"]
            Keywords["keywords.py<br/>(YAKE Keyword Extraction)"]
            Entities["entities.py<br/>(spaCy NER)"]
        end
    end

    subgraph Models["models/"]
        FinSightBERT["FinSightBERT/<br/>Custom Fine-Tuned FinBERT<br/>(PyTorch + Transformers)"]
    end

    subgraph Offline["📓 Offline / Training Track"]
        Notebooks["notebooks/<br/>Training & Evaluation"]
        Datasets["datasets/<br/>5,842 Financial News Samples"]
    end

    Browser -->|"Upload PDF / Text"| UI
    UI --> PDFUtils
    PDFUtils -->|"Extracted Text"| Predict
    PDFUtils -->|"Extracted Text"| Summarizer
    PDFUtils -->|"Extracted Text"| Keywords
    PDFUtils -->|"Extracted Text"| Entities

    Predict -->|"Load Weights"| FinSightBERT
    Predict --> UI
    Summarizer --> UI
    Keywords --> UI
    Entities --> UI

    Datasets -.->|"Train / Fine-tune"| Notebooks
    Notebooks -.->|"Export Weights"| FinSightBERT

    style Browser fill:#1a1a1a,color:#fff,stroke:#fff
    style FinSightBERT fill:#b91c1c,color:#fff,stroke:#fff
    style Predict fill:#1a1a1a,color:#fff,stroke:#fff
    style Notebooks fill:#374151,color:#fff,stroke:#fff
    style Datasets fill:#374151,color:#fff,stroke:#fff
```

**Read on this diagram:** everything inside the dashed "Offline / Training Track" box runs separately from the live app — notebooks consume the dataset to produce the FinSightBERT weights, but the Streamlit app only ever *loads* those weights, it never trains or retrains them at request time. The four `backend/` modules all branch off the same extracted text in parallel rather than chaining into each other.

---

## 📄 Document Processing Pipeline

```mermaid
flowchart TD
    Start(["📤 User Uploads PDF<br/>(financial report / whitepaper / news)"]) --> Extract["pdf_utils.py<br/>Text Extraction (PyMuPDF)"]

    Extract --> Check{"Extraction<br/>Successful?"}
    Check -- "❌ No / Corrupt File" --> Error["Show Error<br/>Prompt Re-upload"]
    Check -- "✅ Yes" --> Fanout["Extracted Text<br/>Ready for Analysis"]

    Fanout --> Sentiment["📊 predict.py<br/>FinSightBERT Inference"]
    Fanout --> Summary["📝 summarizer.py<br/>Generate Summary"]
    Fanout --> KW["🔑 keywords.py<br/>YAKE Extraction"]
    Fanout --> NER["🏷 entities.py<br/>spaCy NER"]

    Sentiment --> SentResult["Positive / Negative / Neutral<br/>+ Confidence Score"]
    Summary --> SummResult["Concise Document Summary"]
    KW --> KWResult["Top Financial / Crypto Keywords"]
    NER --> NERResult["Organizations · People ·<br/>Companies · Financial Entities"]

    SentResult --> Render["🌐 Streamlit UI<br/>Render All Results"]
    SummResult --> Render
    KWResult --> Render
    NERResult --> Render

    style Extract fill:#1a1a1a,color:#fff,stroke:#fff
    style Fanout fill:#1a1a1a,color:#fff,stroke:#fff
    style Sentiment fill:#b91c1c,color:#fff,stroke:#fff
    style Error fill:#7f1d1d,color:#fff,stroke:#fff
```

**Note:** extraction is the single gating step — if it fails, none of the four analyses run. Once text is extracted, sentiment, summarization, keyword extraction, and NER all run independently off that same text rather than feeding into one another, so a slowdown or failure in one (e.g. NER) doesn't block the others.

---

## 🎯 Model Evolution

```mermaid
flowchart LR
    subgraph V1["Version 1"]
        TFIDF["TF-IDF +<br/>Logistic Regression"]
    end

    subgraph V2["Version 2"]
        Pretrained["Pretrained FinBERT<br/>(off-the-shelf)"]
    end

    subgraph V3["Version 3 — Current"]
        FinSightBERT["FinSightBERT<br/>Custom Fine-Tuned"]
        Metrics["Accuracy: 78%<br/>Weighted F1: 0.78"]
    end

    Dataset[("📊 Training Dataset<br/>5,842 Financial<br/>News Samples")]

    TFIDF -->|"Upgrade:<br/>contextual embeddings"| Pretrained
    Pretrained -->|"Fine-tune on<br/>domain data"| FinSightBERT
    Dataset -.->|"Fine-tuning corpus"| FinSightBERT
    FinSightBERT --> Metrics

    style TFIDF fill:#374151,color:#fff,stroke:#fff
    style Pretrained fill:#374151,color:#fff,stroke:#fff
    style FinSightBERT fill:#b91c1c,color:#fff,stroke:#fff
    style Dataset fill:#1a1a1a,color:#fff,stroke:#fff
    style Metrics fill:#1a1a1a,color:#fff,stroke:#fff
```

---

## 📂 Project Structure

```mermaid
graph LR
    Root["FinSight-AI/"]

    Root --> Backend["backend/"]
    Backend --> Predict["predict.py"]
    Backend --> PDFUtils["pdf_utils.py"]
    Backend --> Summarizer["summarizer.py"]
    Backend --> Keywords["keywords.py"]
    Backend --> Entities["entities.py"]

    Root --> Frontend["frontend/"]
    Frontend --> StreamlitApp["streamlit_app.py"]

    Root --> Models["models/"]
    Models --> FinSightBERTDir["FinSightBERT/"]

    Root --> Datasets["datasets/"]
    Root --> Docs["docs/"]
    Root --> Notebooks["notebooks/"]

    style Root fill:#1a1a1a,color:#fff,stroke:#fff
    style Backend fill:#374151,color:#fff,stroke:#fff
    style Frontend fill:#374151,color:#fff,stroke:#fff
    style Models fill:#b91c1c,color:#fff,stroke:#fff
    style FinSightBERTDir fill:#b91c1c,color:#fff,stroke:#fff
```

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
