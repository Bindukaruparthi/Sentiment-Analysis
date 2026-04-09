import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from youtube_api import get_comments
from sentiment import analyze_comment
from utils import extract_video_id

st.set_page_config(page_title="YouTube Sentiment Analysis", layout="wide")

st.title("📊 Live YouTube Sentiment Analysis (NLP)")
st.write("Using VADER (Lexicon-Based Sentiment Analysis)")

# Inputs
api_key = st.text_input("Enter YouTube API Key", type="password")
video_input = st.text_input("Enter YouTube Video URL or ID")

if st.button("Analyze Sentiment"):

    if not api_key or not video_input:
        st.warning("Please enter both API Key and Video URL/ID.")
    else:
        video_id = extract_video_id(video_input)

        comments = get_comments(video_id, api_key)

        if isinstance(comments, dict) and "error" in comments:
            st.error(f"API Error: {comments['error']}")

        elif len(comments) == 0:
            st.error("No comments found. Comments may be disabled.")
        else:

            results = []
            sentiment_counts = {"Positive": 0, "Negative": 0, "Neutral": 0}

            for comment in comments:
                sentiment = analyze_comment(comment)
                sentiment_counts[sentiment] += 1

                results.append({
                    "Comment": comment,
                    "Sentiment": sentiment
                })

            df = pd.DataFrame(results)

            total = len(df)

            # ---------------------------
            # 🔹 Show Percentages
            # ---------------------------
            st.subheader("📌 Sentiment Summary")

            col1, col2, col3 = st.columns(3)

            pos_percent = round((sentiment_counts["Positive"] / total) * 100, 2)
            neg_percent = round((sentiment_counts["Negative"] / total) * 100, 2)
            neu_percent = round((sentiment_counts["Neutral"] / total) * 100, 2)

            col1.metric("😊 Positive", f"{pos_percent}%")
            col2.metric("😡 Negative", f"{neg_percent}%")
            col3.metric("😐 Neutral", f"{neu_percent}%")

            # ---------------------------
            # 🔹 Bar Chart
            # ---------------------------
            st.subheader("📈 Sentiment Distribution")

            fig1 = plt.figure()
            plt.bar(sentiment_counts.keys(), sentiment_counts.values())
            plt.xlabel("Sentiment")
            plt.ylabel("Number of Comments")
            plt.title("Sentiment Analysis Result")
            st.pyplot(fig1)

            # ---------------------------
            # 🔹 WordCloud
            # ---------------------------
            st.subheader("☁ Word Cloud of Comments")

            all_text = " ".join(df["Comment"])

            wordcloud = WordCloud(width=800, height=400,
                                  background_color="white").generate(all_text)

            fig2 = plt.figure(figsize=(10,5))
            plt.imshow(wordcloud, interpolation="bilinear")
            plt.axis("off")
            st.pyplot(fig2)

            # ---------------------------
            # 🔹 Show Data
            # ---------------------------
            st.subheader("📋 Detailed Comments")
            st.dataframe(df)