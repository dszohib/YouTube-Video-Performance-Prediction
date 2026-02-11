import streamlit as st
from src.predict import predict_views

st.set_page_config(page_title="YouTube Views Predictor", layout="centered")

st.title("📊 YouTube Video Performance Prediction System")
st.write("Predict estimated **views** based on video metadata.")

title_length = st.slider("Title Length (characters)", 10, 100, 40)
tags_count = st.slider("Tags Count", 1, 30, 10)
duration_minutes = st.slider("Video Duration (minutes)", 1, 60, 10)
subscribers = st.number_input("Channel Subscribers", min_value=100, max_value=1000000, value=50000)
like_ratio = st.slider("Like Ratio", 0.40, 0.99, 0.85)
comments = st.number_input("Expected Comments", min_value=0, max_value=50000, value=100)

upload_day = st.selectbox("Upload Day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
category = st.selectbox("Category", ["Education", "Entertainment", "Gaming", "Tech", "Finance", "Lifestyle", "Music"])

if st.button("🚀 Predict Views"):
    input_data = {
        "title_length": title_length,
        "tags_count": tags_count,
        "duration_minutes": duration_minutes,
        "subscribers": subscribers,
        "like_ratio": like_ratio,
        "comments": comments,
        "upload_day": upload_day,
        "category": category
    }

    prediction = predict_views(input_data)
    st.success(f"📌 Predicted Views: **{prediction:,}**")
