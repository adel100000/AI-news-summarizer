# utils.py
import re
from textblob import TextBlob

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\[[0-9]*\]', '', text)
    text = text.strip()
    return text

def estimate_reading_time(text, wpm=200):
    words = len(text.split())
    return round(words / wpm, 2)

def sentiment_analysis(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"
