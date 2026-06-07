from predict import predict_sentiment

tests = [
    "Company reports record profits",
    "Exchange hacked and millions stolen",
    "Bitcoin ETF approved by SEC"
]

for t in tests:

    print("\n", t)

    print(
        predict_sentiment(t)
    )