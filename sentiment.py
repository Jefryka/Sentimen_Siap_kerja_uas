from transformers import pipeline

model = pipeline(
    "sentiment-analysis",
    model="indobenchmark/indobert-base-p1"
)

def analyze_sentiment(text):
    return model(text)[0]