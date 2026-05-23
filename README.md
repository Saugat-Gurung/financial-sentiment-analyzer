# 📈 Financial News Sentiment Analyzer

## Project Overview
This is a Natural Language Processing (NLP) web application designed to monitor live market mood. It dynamically scrapes real-time financial news from Google News RSS feeds and analyzes the text using a deep learning Transformer model to determine if the market sentiment is Bullish, Bearish, or Neutral. 

## Technical Architecture
* **Language:** Python
* **User Interface:** Streamlit
* **AI Engine:** FinBERT (ProsusAI) via Hugging Face `transformers`
* **Data Ingestion:** `requests` and `xml.etree.ElementTree` for live RSS parsing

## Core Features
* **Live Web Scraping:** Bypasses static datasets to pull the absolute latest headlines for any user-inputted stock ticker (e.g., NVDA, TSLA, AAPL).
* **Contextual NLP:** Utilizes a neural network specifically trained on financial texts, allowing it to understand the nuance between a "missed rally" (Neutral) and "doubled revenue" (Positive).
* **Interactive Dashboard:** Features a clean, component-driven UI with top-level metric counters and expandable data rows for full transparency into the AI's confidence scores.

## Installation and Setup
To run this application locally, ensure you have Python installed, then follow these steps:

1. Clone this repository to your local machine.
2. Open your terminal and create a virtual environment:
   ```bash
   python -m venv .venv

   Activate the virtual environment:

For Windows:

Bash
.\.venv\Scripts\activate
For Mac/Linux:

Bash
source .venv/bin/activate
Install the required dependencies:

Bash
pip install transformers torch torchvision requests streamlit
Running the Application
Launch the Streamlit web server by running the following command in your terminal:

Bash
streamlit run app.py
The dashboard will automatically open in your default web browser at http://localhost:8501.