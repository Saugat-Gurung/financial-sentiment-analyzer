import streamlit as st
import requests
import xml.etree.ElementTree as ET
from transformers import pipeline

# 1. Page Configuration (Sets the layout to be wider and cleaner)
st.set_page_config(page_title="Market Mood AI", page_icon="🏦", layout="wide")

# 2. Sidebar Controls
with st.sidebar:
    st.header("⚙️ System Controls")
    ticker = st.text_input("Target Stock Ticker (e.g., TSLA):", "NVDA").upper()
    analyze_btn = st.button("Analyze Live Market", type="primary")
    
    st.markdown("---")
    st.markdown("**Technical Architecture:**")
    st.markdown("- **Data Source:** Live Google News RSS")
    st.markdown("- **AI Engine:** FinBERT (Deep Learning)")
    st.markdown("- **Task:** Financial Sentiment Analysis")

# 3. Main Dashboard Header
st.title("🏦 Live Financial Sentiment Engine")
st.markdown("Real-time Natural Language Processing pipeline for market monitoring.")

# 4. Load AI Model
@st.cache_resource
def load_model():
    return pipeline("sentiment-analysis", model="ProsusAI/finbert")

with st.spinner("Initializing AI Engine..."):
    analyzer = load_model()

# 5. Core Application Logic (Only runs when button is clicked)
if analyze_btn:
    st.markdown("---")
    
    # Fetch Data
    url = f"https://news.google.com/rss/search?q={ticker}+stock&hl=en-US&gl=US&ceid=US:en"
    response = requests.get(url)
    root = ET.fromstring(response.text)
    items = root.findall('.//item')[:5] 
    
    # Counters and Storage
    pos_count, neg_count, neu_count = 0, 0, 0
    results_data = []
    
    # Analyze Data
    for item in items:
        title = item.find('title').text
        result = analyzer(title)[0]
        label = result['label'].upper()
        score = result['score'] * 100
        
        if label == "POSITIVE": pos_count += 1
        elif label == "NEGATIVE": neg_count += 1
        else: neu_count += 1
        
        # Save the result to display later
        results_data.append({"title": title, "label": label, "score": score})

    # Display 1: Top Level Metrics
    st.subheader(f"📊 Sentiment Overview: {ticker}")
    col1, col2, col3 = st.columns(3)
    col1.metric("Positive Signals", pos_count)
    col2.metric("Negative Signals", neg_count)
    col3.metric("Neutral Signals", neu_count)
    
    st.markdown("---")
    
    # Display 2: Clean Expandable News Feed
    st.subheader("📰 Processed Headlines")
    for data in results_data:
        with st.expander(f"{data['title']}"):
            if data['label'] == "POSITIVE":
                st.success(f"**AI VERDICT:** {data['label']} | **Confidence:** {data['score']:.1f}%")
            elif data['label'] == "NEGATIVE":
                st.error(f"**AI VERDICT:** {data['label']} | **Confidence:** {data['score']:.1f}%")
            else:
                st.info(f"**AI VERDICT:** {data['label']} | **Confidence:** {data['score']:.1f}%")
                
    # Display 3: Final Recommendation
    st.markdown("---")
    if pos_count > neg_count:
        st.success(f"### Final Verdict: BULLISH 📈")
    elif neg_count > pos_count:
        st.error(f"### Final Verdict: BEARISH 📉")
    else:
        st.warning(f"### Final Verdict: NEUTRAL ⚖️")