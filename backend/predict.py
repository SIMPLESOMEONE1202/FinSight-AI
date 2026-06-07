from pathlib import Path
import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    BASE_DIR /
    "models" /
    "FinSightBERT"
)

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_PATH
)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_PATH
)

model.eval()

id2label = {
    0: "positive",
    1: "negative",
    2: "neutral"
}


def predict_sentiment(text):

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=128
    )

    with torch.no_grad():

        outputs = model(**inputs)

    probs = torch.softmax(
        outputs.logits,
        dim=1
    )

    prediction = torch.argmax(
        probs,
        dim=1
    ).item()

    confidence = probs[0][prediction].item()

    return {
        "sentiment": id2label[prediction],
        "confidence": round(confidence, 3)
    }