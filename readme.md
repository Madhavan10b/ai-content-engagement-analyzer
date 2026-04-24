# 🚀 AI Content Engagement & Emotion Analyzer

An NLP-based system that evaluates emotional cues in text and predicts engagement and attention levels in digital content.

---

## 🧠 Overview

This project combines **Natural Language Processing (NLP)** techniques with **OCR (Optical Character Recognition)** to analyze both text and image-based content.

The system extracts emotional signals, sentiment polarity, and attention patterns to compute a final **Engagement Score**.

---

## ⚙️ How It Works

1. Input content (Text or Image)
2. Extract text (if image using OCR)
3. Perform:
   - Emotion Detection (Transformer Model)
   - Sentiment Analysis (VADER)
   - Attention Signal Extraction
4. Compute Engagement Score

---

## 📊 Model Components

| Component              | Technique Used                              |
|----------------------|---------------------------------------------|
| Emotion Detection     | DistilRoBERTa Transformer                   |
| Sentiment Analysis    | VADER                                       |
| Attention Signals     | Regex + Heuristics                          |
| OCR (Image Support)   | Tesseract OCR                               |
| UI Framework          | Streamlit                                   |

---

## 🔍 Features

- ✅ Emotion detection using transformers  
- ✅ Sentiment analysis using VADER  
- ✅ Attention signal extraction  
- ✅ Engagement score prediction  
- ✅ Image support using OCR (Tesseract)  
- ✅ Clean interactive UI  

---

## 📈 Engagement Formula

The engagement score is calculated as:
Engagement = (Emotion * 0.4) + (Sentiment * 0.3) + (Attention * 0.3)


Scaled to a range of **0–100**

---

## 🖼️ Example Output

| Input Text                                      | Emotion | Sentiment | Engagement |
|------------------------------------------------|--------|----------|-----------|
| "This is AMAZING!!! You need this now!!!"       | Joy    | 0.9      | 85+       |
| "I am very disappointed with this service."     | Sad    | -0.7     | 60        |

---

## 🛠️ Tech Stack

- Python  
- Streamlit  
- Hugging Face Transformers  
- VADER Sentiment  
- Tesseract OCR  
- Pillow  

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py

simply just go on -  https://madhavan.streamlit.app/
