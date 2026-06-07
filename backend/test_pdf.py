from pdf_utils import extract_text_from_pdf
from predict import predict_sentiment

text = extract_text_from_pdf("sample.pdf")

result = predict_sentiment(text[:5000])

print(result)