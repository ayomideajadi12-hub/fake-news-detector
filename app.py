import streamlit as st
from transformers import pipeline

# Page config
st.set_page_config(
    page_title="Fake News Detector Nigeria",
    page_icon="📰",
    layout="centered"
)

# Title
st.title("📰 Fake News Detector")
st.subheader("Powered by AI — Built for Nigeria")
st.write("Paste any news headline below and the AI will tell you if it's Real or Fake.")

# Load model
@st.cache_resource
def load_model():
    return pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

classifier = load_model()
labels = ["real news", "fake news"]

# Input
headline = st.text_area("Enter a news headline:", placeholder="e.g. CBN raises interest rate to control inflation...")

# Button
if st.button("🔍 Analyze Headline"):
    if headline.strip() == "":
        st.warning("Please enter a headline first!")
    else:
        with st.spinner("Analyzing..."):
            result = classifier(headline, labels)
            top_label = result["labels"][0]
            confidence = round(result["scores"][0] * 100, 2)

        if top_label == "fake news":
            st.error(f"🔴 FAKE NEWS — {confidence}% confident")
        else:
            st.success(f"🟢 REAL NEWS — {confidence}% confident")

        st.progress(int(confidence))
        st.caption(f"Confidence score: {confidence}%")

st.markdown("---")