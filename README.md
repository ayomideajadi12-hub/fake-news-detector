# 📰 Fake News Detector — Powered by AI

A machine learning web app that detects whether a news headline is **Real or Fake** using NLP and zero-shot classification. Built specifically for Nigerian news context.

## 🔗 Live Demo
👉 [Try it here](https://fake-news-detector-x9pmrznxf5n897qjo9tbvr.streamlit.app)

## 🧠 How It Works
1. User pastes a news headline into the text box
2. The app sends it to a pre-trained Facebook BART model via Hugging Face
3. The model uses zero-shot classification to judge if it's real or fake
4. Result is displayed with a confidence score and color coding

## 🛠️ Tech Stack
| Tool | Purpose |
|------|---------|
| Python | Core language |
| Hugging Face Transformers | AI model (facebook/bart-large-mnli) |
| Streamlit | Web app framework |
| Pandas | Data handling |

## 🚀 Run Locally
```bash
git clone https://github.com/ayomideajadi12-hub/fake-news-detector.git
cd fake-news-detector
pip install -r requirements.txt
streamlit run app.py
```

## 📊 Sample Results
| Headline | Result | Confidence |
|----------|--------|------------|
| CBN raises interest rate to 27.5% | ✅ REAL | 95.93% |
| Nigeria wins 2026 FIFA World Cup 10-0 | ✅ REAL | 97.04% |
| NNPC reduces petrol price to N400 | ✅ REAL | 96.46% |

## 👨‍💻 Built By
Ayomide Ajadi — AI/ML Developer

## 📄 License
MIT
