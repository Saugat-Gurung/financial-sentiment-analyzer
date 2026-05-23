import requests
import xml.etree.ElementTree as ET
from transformers import pipeline

print("Loading the financial AI brain...")
# We load the FinBERT model
analyzer = pipeline("sentiment-analysis", model="ProsusAI/finbert")

# We use input() to make the terminal pause and ask the user a question
ticker = input("\nEnter a stock ticker symbol (e.g., AAPL, TSLA, MSFT, NVDA): ").upper()
print(f"\nFetching live news for {ticker}...")

# The URL now dynamically updates based on whatever you typed
url = f"https://news.google.com/rss/search?q={ticker}+stock&hl=en-US&gl=US&ceid=US:en"
response = requests.get(url)
root = ET.fromstring(response.text)
items = root.findall('.//item')

print("\n==================================")
print(f"   LIVE MARKET MOOD: {ticker}")
print("==================================")

# We will keep track of the good and bad news
positive_count = 0
negative_count = 0

for i in range(5):
    title = items[i].find('title').text
    result = analyzer(title)[0] 
    label = result['label'].upper()
    score = result['score'] * 100 
    
    # Add to our tally based on the AI's verdict
    if label == "POSITIVE":
        positive_count += 1
    elif label == "NEGATIVE":
        negative_count += 1
        
    print(f"\n{i+1}. {title}")
    print(f"   --> AI VERDICT: {label} (Confidence: {score:.1f}%)")

# Print out the final aggregated score
print("\n==================================")
print("   FINAL DAILY SUMMARY")
print("==================================")
if positive_count > negative_count:
    print(f"Overall Market Sentiment for {ticker} is BULLISH 📈")
elif negative_count > positive_count:
    print(f"Overall Market Sentiment for {ticker} is BEARISH 📉")
else:
    print(f"Overall Market Sentiment for {ticker} is NEUTRAL ⚖️")