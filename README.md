# 🎭 Sentiment Analysis NLP Web App

A machine learning web app that detects whether a movie review 
is **Positive** or **Negative** using Natural Language Processing.

Built completely from scratch — from raw data to a live web app!

---

## 🚀 Live Demo
[Click here to try the app](#) <!-- Add your live link after Step 9 -->

---

## 📸 Screenshot
<!-- Add screenshot after deployment -->

---

## 🧠 How It Works
1. User types any text or review
2. Text gets cleaned (remove symbols, stopwords etc.)
3. TF-IDF converts text to numbers
4. Trained ML model predicts sentiment
5. Result shown with confidence score

---

## 📊 Dataset
- **IMDB Movie Reviews Dataset** — 50,000 reviews
- Source: [Kaggle](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews)
- Labels: Positive / Negative (perfectly balanced)

---

## 🔧 Tech Stack
| Tool | Purpose |
|------|---------|
| Python | Core language |
| Pandas & NumPy | Data handling |
| NLTK | Text preprocessing |
| Scikit-learn | ML model training |
| TF-IDF | Text vectorization |
| Flask | Web framework |
| HTML & CSS | Frontend |

---

## 📈 Model Performance
| Model | Accuracy |
|-------|----------|
| Logistic Regression | ~89% |
| Naive Bayes | ~86% |
| Random Forest | ~85% |

✅ Best model saved and deployed!

---

## 📁 Project Structure


sentiment-analysis-nlp/
│
├── dataset/              ← Dataset folder
├── notebooks/            ← Jupyter notebooks
│   ├── 01_EDA.ipynb
│   ├── 02_Preprocessing.ipynb
│   └── 03_Model_Training.ipynb
├── models/               ← Saved ML models
│   ├── sentiment_model.pkl
│   └── tfidf_vectorizer.pkl
├── app/                  ← Flask web app
│   ├── app.py
│   └── templates/
│       └── index.html
├── requirements.txt
└── README.md



---

## ⚙️ How to Run Locally
```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/sentiment-analysis-nlp.git

# Go into the folder
cd sentiment-analysis-nlp

# Install requirements
pip install -r requirements.txt

# Run the app
cd app
python app.py
```

Then open `http://127.0.0.1:5000` in your browser!

---

## 👨‍💻 Author
ANSHUMAAN PRAKASH
