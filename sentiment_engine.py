from transformers import pipeline

print("Downloading the financial AI model. This might take a minute or two...")

# This single line downloads FinBERT and sets up the whole neural network
analyzer = pipeline("sentiment-analysis", model="ProsusAI/finbert")

print("\nModel loaded successfully! Feeding it a test sentence...")

# This is the sentence we want the AI to read
test_headline = "The company reported a massive increase in profits for the third quarter."

# We ask the AI to analyze the sentence
result = analyzer(test_headline)

print("\n--- The AI Conclusion ---")
print(result)