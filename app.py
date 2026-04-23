import streamlit as st

# ✅ MUST BE FIRST
st.set_page_config(page_title="AI Engagement Analyzer", layout="wide")

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from transformers import pipeline
import pytesseract
from PIL import Image
import re

# ⚠️ Windows Tesseract Path
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# ---------------- SESSION STATE ----------------
if "text" not in st.session_state:
    st.session_state.text = ""

# ---------------- STYLE ----------------
st.markdown("""
<style>
body { background-color: #0e1117; }
.card {
    padding: 20px;
    border-radius: 15px;
    background: #1c1f26;
    margin-bottom: 20px;
}
.metric {
    font-size: 20px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ---------------- MODELS ----------------
sentiment_analyzer = SentimentIntensityAnalyzer()

@st.cache_resource
def load_emotion_model():
    return pipeline(
        "text-classification",
        model="j-hartmann/emotion-english-distilroberta-base",
        top_k=None
    )

emotion_classifier = load_emotion_model()

# ---------------- HEADER ----------------
st.title("🚀 AI Content Engagement & Emotion Analyzer")
st.caption("Analyze emotional cues & predict engagement of text or image content")

# ---------------- INPUT ----------------
input_mode = st.radio("Choose Input Type:", ["Text", "Image"])

# -------- TEXT INPUT --------
if input_mode == "Text":
    st.session_state.text = st.text_area(
        "Enter your content",
        value=st.session_state.text,
        height=150
    )

# -------- IMAGE INPUT --------
elif input_mode == "Image":
    uploaded_file = st.file_uploader("Upload image", type=["png", "jpg", "jpeg"])

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, use_column_width=True)

        extracted_text = pytesseract.image_to_string(image)

        if extracted_text.strip() == "":
            st.error("⚠️ No readable text found in the image. Try a clearer image.")
        else:
            st.write("📝 Extracted Text:", extracted_text)
            st.session_state.text = extracted_text

# ---------------- ATTENTION FUNCTION ----------------
def get_attention_score(text):
    score = 0
    score += text.count("!") * 0.1
    score += text.count("?") * 0.1
    caps = len(re.findall(r'\b[A-Z]{2,}\b', text))
    score += caps * 0.2
    if len(text.split()) > 20:
        score += 0.2
    return min(score, 1)

# ---------------- ANALYSIS ----------------
if st.button("Analyze", use_container_width=True):
    text = st.session_state.text

    if text.strip() == "":
        st.warning("Enter valid content")
    else:
        sentiment = sentiment_analyzer.polarity_scores(text)
        sentiment_score = sentiment['compound']

        emotions = emotion_classifier(text)[0]
        top_emotion = max(emotions, key=lambda x: x['score'])
        emotion_intensity = top_emotion['score']

        attention_score = get_attention_score(text)

        engagement = (
            emotion_intensity * 0.4 +
            abs(sentiment_score) * 0.3 +
            attention_score * 0.3
        ) * 100

        # ---------------- OUTPUT ----------------
        st.markdown("## 📊 Results")

        col1, col2, col3, col4 = st.columns(4)

        col1.markdown(f"<div class='card'><div class='metric'>Emotion</div>{top_emotion['label']}</div>", unsafe_allow_html=True)
        col2.markdown(f"<div class='card'><div class='metric'>Intensity</div>{round(emotion_intensity,2)}</div>", unsafe_allow_html=True)
        col3.markdown(f"<div class='card'><div class='metric'>Sentiment</div>{round(sentiment_score,2)}</div>", unsafe_allow_html=True)
        col4.markdown(f"<div class='card'><div class='metric'>Attention</div>{round(attention_score,2)}</div>", unsafe_allow_html=True)

        st.markdown("### 🔥 Engagement Score")
        st.progress(int(engagement))
        st.success(f"{round(engagement,2)} / 100")

        if engagement > 70:
            st.success("🚀 High Engagement Content")
        elif engagement > 40:
            st.info("⚡ Moderate Engagement")
        else:
            st.warning("📉 Low Engagement")