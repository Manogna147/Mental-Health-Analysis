import streamlit as st
from textblob import TextBlob
from resources import get_quote, get_music_link
from llm_response import generate_response

# Sentiment analysis function
def analyze_sentiment(message):
    blob = TextBlob(message)
    polarity = blob.sentiment.polarity

    if polarity > 0.2:
        return "positive"
    elif polarity < -0.2:
        return "negative"
    else:
        return "neutral"

# Streamlit UI
st.title("📝 Sentiment Analysis App")
st.write("Type any text below to find out if it's positive, negative, or neutral.")

# Text input
user_input = st.text_area("Enter your message here:")

# Analyze button
if st.button("Analyze Sentiment"):
    if user_input.strip() == "":
        st.warning("Please enter some text to analyze.")
    else:
        result = analyze_sentiment(user_input)
        st.success(f"Sentiment: **{result}**")
