import streamlit as st
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.append(str(BASE_DIR / "backend"))

from keywords import extract_keywords
from entities import extract_entities
from predict import predict_sentiment
from summarizer import summarize_text
from pdf_utils import extract_text_from_pdf

st.set_page_config(
    page_title="FinSight AI",
    page_icon="📈",
    layout="wide"
)

st.title("📈 FinSight AI")
st.subheader("Financial & Crypto Document Intelligence Platform")

tab1, tab2 = st.tabs(
    [
        "Headline Analysis",
        "PDF Analysis"
    ]
)

# -----------------------------------
# HEADLINE ANALYSIS
# -----------------------------------

with tab1:

    st.header("Financial News Sentiment")

    headline = st.text_area(
        "Enter a financial or crypto headline",
        height=120
    )

    if st.button("Analyze Headline"):

        if headline.strip():

            result = predict_sentiment(headline)

            st.success(
                f"Sentiment: {result['sentiment'].upper()}"
            )

            st.metric(
                "Confidence",
                f"{result['confidence'] * 100:.1f}%"
            )

# -----------------------------------
# PDF ANALYSIS
# -----------------------------------
with tab2:

    st.header("Upload Financial PDF")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        temp_path = BASE_DIR / "temp.pdf"

        with open(temp_path, "wb") as f:
            f.write(uploaded_file.read())

        # Extract text
        text = extract_text_from_pdf(temp_path)

        # Preview
        st.subheader("Extracted Text Preview")

        st.text_area(
            "Preview",
            text[:3000],
            height=250
        )

        # -------- SUMMARY SECTION --------

        summary = summarize_text(
            text[:4000]
        )

        st.subheader("AI Summary")

        st.write(summary)

        keywords = extract_keywords(text[:5000])

        st.subheader("Key Topics")

        cols = st.columns(3)

        for i, keyword in enumerate(keywords):
            cols[i % 3].info(keyword)

        entities = extract_entities(text[:5000])

        st.subheader("Detected Entities")

        for entity in entities[:20]:
            st.write(f"{entity['text']} ({entity['label']})")

        # -------- SENTIMENT SECTION --------
        if st.button("Analyze PDF"):
            analysis_text = text[:5000]

            result = predict_sentiment(analysis_text)

            sentiment = result["sentiment"]

            if sentiment == "positive":

                st.success("🟢 POSITIVE")

            elif sentiment == "negative":

                st.error("🔴 NEGATIVE")

            else:

                st.warning("🟡 NEUTRAL")

            st.metric("Confidence", f"{result['confidence'] * 100:.1f}%")