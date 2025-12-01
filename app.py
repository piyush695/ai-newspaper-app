# import streamlit as st
# from pymongo import MongoClient
# from datetime import datetime
# import os
# client = MongoClient(os.getenv("MONGO_URI"))


# # ----------------------------------------------------
# # MongoDB Connection
# # ----------------------------------------------------
# client = MongoClient(
#     "mongodb+srv://bloomberg:23172410@cluster0.drr2ppd.mongodb.net/?retryWrites=true&w=majority"
# )
# db = client["reddit_data"]
# collection = db["real_time_news"]

# # ----------------------------------------------------
# # Streamlit Page Setup
# # ----------------------------------------------------
# st.set_page_config(page_title="AI Newspaper", layout="wide")

# # Global newspaper CSS
# st.markdown("""
#     <style>
#         body {
#             background-color: #f8f8f8;
#             color: #000000;
#             font-family: 'Georgia', serif;
#         }
#         .headline {
#             font-size: 26px;       /* smaller headline */
#             font-weight: bold;
#             color: #00264d;        /* deep blue */
#             margin-bottom: 3px;
#             line-height: 1.2;
#         }
#         .author-date {
#             color: #555;
#             font-size: 12px;       /* more compact */
#             margin-bottom: 8px;
#         }
#         .summary {
#             font-size: 15px;
#             line-height: 1.45;     /* tighter line spacing */
#             margin-bottom: 10px;   /* smaller gap */
#             color: #222;
#         }
#         .read-link {
#             font-size: 14px;
#             color: #b30000 !important;
#             text-decoration: none;
#         }
#         .article-box {
#             background-color: white;
#             padding: 12px;          /* reduced padding */
#             border: 1px solid #ccc;
#             margin-bottom: 15px;
#         }
#         .divider {
#             border-top: 2px solid black;
#             margin: 10px 0 20px 0;
#         }
#         .newspaper-title {
#             text-align: center;
#             font-size: 42px;        /* reduced size */
#             font-weight: bold;
#             margin-bottom: 0px;
#         }
#         .newspaper-date {
#             text-align: center;
#             font-size: 14px;
#             color: #444;
#             margin-bottom: 20px;
#         }
#     </style>
# """, unsafe_allow_html=True)


# # ----------------------------------------------------
# # Newspaper Header
# # ----------------------------------------------------
# st.markdown('<div class="newspaper-title">HOLA PRIME DAILY TIMES</div>', unsafe_allow_html=True)
# st.markdown(f'<div class="newspaper-date">{datetime.now().strftime("%A, %d %B %Y")}</div>', unsafe_allow_html=True)
# st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# # ----------------------------------------------------
# # Fetch Articles
# # ----------------------------------------------------
# articles = list(collection.find().sort("date", -1))

# # ----------------------------------------------------
# # Column-based Newspaper Layout
# # ----------------------------------------------------
# col1, col2 = st.columns(2)

# for index, article in enumerate(articles):

#     title = article.get("title", "")
#     creator = article.get("creator", "Unknown")
#     date = article.get("date", "")
#     summary = article.get("summary", "")
#     link = article.get("link", "#")

#     article_html = f"""
#         <div class="article-box">
#             <div class="headline">{title}</div>
#             <div class="author-date">By {creator} • {date}</div>
#             <div class="summary">{summary}</div>
#             <a href="{link}" class="read-link" target="_blank">Read more →</a>
#         </div>
#     """

#     # Alternate columns for a newspaper effect
#     if index % 2 == 0:
#         col1.markdown(article_html, unsafe_allow_html=True)
#     else:
#         col2.markdown(article_html, unsafe_allow_html=True)


# =================================



# 2nd stage
import streamlit as st
from pymongo import MongoClient
from datetime import datetime, date
from dotenv import load_dotenv
from dateutil import parser
import os

# ----------------------------------------------------
# Load Environment Variables
# ----------------------------------------------------
load_dotenv()
mongo_uri = os.getenv("MONGO_URI")

if not mongo_uri:
    st.error("❌ MONGO_URI missing.")
    st.stop()

# ----------------------------------------------------
# MongoDB Connection
# ----------------------------------------------------
client = MongoClient(mongo_uri)
db = client["reddit_data"]
collection = db["real_time_news"]

# ----------------------------------------------------
# Streamlit Page Setup
# ----------------------------------------------------
st.set_page_config(page_title="AI Newspaper", layout="wide")

# ----------------------------------------------------
# Sidebar: Calendar filter only
# ----------------------------------------------------
st.sidebar.header("Filters")

selected_date = st.sidebar.date_input(
    "Filter by Date",
    None
)

# ----------------------------------------------------
# Fetch Articles
# ----------------------------------------------------
articles_raw = list(collection.find())

# Convert string date → naive datetime
for art in articles_raw:
    raw_date = art.get("date", "")
    try:
        dt = parser.parse(raw_date)
        if dt.tzinfo:
            dt = dt.replace(tzinfo=None)
        art["date_obj"] = dt
    except:
        art["date_obj"] = datetime.min  # fallback

# ----------------------------------------------------
# Apply date filter
# ----------------------------------------------------
if selected_date:
    start = datetime.combine(selected_date, datetime.min.time())
    end = datetime.combine(selected_date, datetime.max.time())
    articles_filtered = [
        a for a in articles_raw
        if start <= a["date_obj"] <= end
    ]
else:
    articles_filtered = articles_raw

# ----------------------------------------------------
# Always sort newest first
# ----------------------------------------------------
articles = sorted(
    articles_filtered,
    key=lambda x: x["date_obj"],
    reverse=True  # newest first
)

# ----------------------------------------------------
# Global CSS
# ----------------------------------------------------
st.markdown("""
<style>
    body {
        background-color: #f8f8f8;
        color: #000000;
        font-family: 'Georgia', serif;
    }
    .headline { font-size: 26px; font-weight: bold; color: #00264d; margin-bottom: 3px; }
    .author-date { color: #555; font-size: 12px; margin-bottom: 8px; }
    .summary { font-size: 15px; line-height: 1.45; margin-bottom: 10px; color: #222; }
    .read-link { font-size: 14px; color: #b30000 !important; text-decoration: none; }
    .article-box { background:white; padding:12px; border:1px solid #ccc; margin-bottom:15px; }
    .divider { border-top:2px solid black; margin:10px 0 20px 0; }
    .newspaper-title { text-align:center; font-size:42px; font-weight:bold; margin-bottom:0px; }
    .newspaper-date { text-align:center; font-size:14px; color:#444; margin-bottom:20px; }
</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# Newspaper Header
# ----------------------------------------------------
st.markdown('<div class="newspaper-title">Hola Prime - Daily News ( AI Agent)</div>', unsafe_allow_html=True)
st.markdown(
    f'<div class="newspaper-date">{datetime.now().strftime("%A, %d %B %Y")}</div>',
    unsafe_allow_html=True,
)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ----------------------------------------------------
# 2-Column Layout
# ----------------------------------------------------
col1, col2 = st.columns(2)

for index, article in enumerate(articles):

    title = article.get("title", "")
    creator = article.get("creator", "Unknown")
    date_text = article.get("date", "")
    summary = article.get("summary", "")
    link = article.get("link", "#")

    article_html = f"""
        <div class="article-box">
            <div class="headline">{title}</div>
            <div class="author-date">By {creator} • {date_text}</div>
            <div class="summary">{summary}</div>
            <a href="{link}" class="read-link" target="_blank">Read more →</a>
        </div>
    """

    if index % 2 == 0:
        col1.markdown(article_html, unsafe_allow_html=True)
    else:
        col2.markdown(article_html, unsafe_allow_html=True)
