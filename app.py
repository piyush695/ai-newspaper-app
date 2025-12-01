import streamlit as st
from pymongo import MongoClient
from datetime import datetime
import os
client = MongoClient(os.getenv("MONGO_URI"))


# ----------------------------------------------------
# MongoDB Connection
# ----------------------------------------------------
client = MongoClient(
    "mongodb+srv://bloomberg:23172410@cluster0.drr2ppd.mongodb.net/?retryWrites=true&w=majority"
)
db = client["reddit_data"]
collection = db["real_time_news"]

# ----------------------------------------------------
# Streamlit Page Setup
# ----------------------------------------------------
st.set_page_config(page_title="AI Newspaper", layout="wide")

# Global newspaper CSS
st.markdown("""
    <style>
        body {
            background-color: #f8f8f8;
            color: #000000;
            font-family: 'Georgia', serif;
        }
        .headline {
            font-size: 26px;       /* smaller headline */
            font-weight: bold;
            color: #00264d;        /* deep blue */
            margin-bottom: 3px;
            line-height: 1.2;
        }
        .author-date {
            color: #555;
            font-size: 12px;       /* more compact */
            margin-bottom: 8px;
        }
        .summary {
            font-size: 15px;
            line-height: 1.45;     /* tighter line spacing */
            margin-bottom: 10px;   /* smaller gap */
            color: #222;
        }
        .read-link {
            font-size: 14px;
            color: #b30000 !important;
            text-decoration: none;
        }
        .article-box {
            background-color: white;
            padding: 12px;          /* reduced padding */
            border: 1px solid #ccc;
            margin-bottom: 15px;
        }
        .divider {
            border-top: 2px solid black;
            margin: 10px 0 20px 0;
        }
        .newspaper-title {
            text-align: center;
            font-size: 42px;        /* reduced size */
            font-weight: bold;
            margin-bottom: 0px;
        }
        .newspaper-date {
            text-align: center;
            font-size: 14px;
            color: #444;
            margin-bottom: 20px;
        }
    </style>
""", unsafe_allow_html=True)


# ----------------------------------------------------
# Newspaper Header
# ----------------------------------------------------
st.markdown('<div class="newspaper-title">THE AI DAILY TIMES</div>', unsafe_allow_html=True)
st.markdown(f'<div class="newspaper-date">{datetime.now().strftime("%A, %d %B %Y")}</div>', unsafe_allow_html=True)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ----------------------------------------------------
# Fetch Articles
# ----------------------------------------------------
articles = list(collection.find().sort("date", -1))

# ----------------------------------------------------
# Column-based Newspaper Layout
# ----------------------------------------------------
col1, col2 = st.columns(2)

for index, article in enumerate(articles):

    title = article.get("title", "")
    creator = article.get("creator", "Unknown")
    date = article.get("date", "")
    summary = article.get("summary", "")
    link = article.get("link", "#")

    article_html = f"""
        <div class="article-box">
            <div class="headline">{title}</div>
            <div class="author-date">By {creator} • {date}</div>
            <div class="summary">{summary}</div>
            <a href="{link}" class="read-link" target="_blank">Read more →</a>
        </div>
    """

    # Alternate columns for a newspaper effect
    if index % 2 == 0:
        col1.markdown(article_html, unsafe_allow_html=True)
    else:
        col2.markdown(article_html, unsafe_allow_html=True)
