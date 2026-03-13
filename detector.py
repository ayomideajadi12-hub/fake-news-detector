import pandas as pd
from transformers import pipeline

# Load the zero-shot classification model
print("Loading AI model... (this may take a minute the first time)")
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

# Define labels
labels = ["real news", "fake news"]

def check_headline(headline):
    result = classifier(headline, labels)
    top_label = result["labels"][0]
    confidence = round(result["scores"][0] * 100, 2)
    return top_label.upper(), confidence

# Test with 5 Nigerian headlines
headlines = [
    "Tinubu signs new executive order on electricity tariff reduction",
    "Nigeria wins 2026 FIFA World Cup with 10-0 victory over Brazil",
    "CBN raises interest rate to 27.5% to combat inflation",
    "Dangote refinery begins full petrol distribution across Nigeria",
    "Peter Obi declared winner of 2023 election by Supreme Court"
]

print("\n--- FAKE NEWS DETECTOR RESULTS ---\n")
for headline in headlines:
    label, confidence = check_headline(headline)
    print(f"Headline: {headline}")
    print(f"Result: {label} ({confidence}% confident)")
    print("-" * 60)