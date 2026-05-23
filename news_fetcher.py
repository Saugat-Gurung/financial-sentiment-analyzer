import requests
import xml.etree.ElementTree as ET

# We will test this with Tesla, but we can change it to any stock ticker later
ticker = "TSLA"
print(f"Connecting to Google News to fetch live articles for {ticker}...")

# This is the secret URL that asks Google for the raw data feed of a specific stock
url = f"https://news.google.com/rss/search?q={ticker}+stock&hl=en-US&gl=US&ceid=US:en"

# We use the 'requests' library to knock on Google's door and grab the data
response = requests.get(url)

# Google hands us the data in a messy XML format. This built-in tool cleans it up so Python can read it.
root = ET.fromstring(response.text)

print("\n--- Live Data Successfully Downloaded ---")
print("Here are the top 5 most recent headlines right now:\n")

# We dig through the data to find all the news 'items' and print out the first 5 titles
items = root.findall('.//item')
for i in range(5):
    title = items[i].find('title').text
    print(f"{i+1}. {title}")