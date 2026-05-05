from flask import Flask, render_template, request
import joblib
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('stopwords')
nltk.download('wordnet')

app = Flask(__name__)

# Load saved model and vectorizer
model = joblib.load(r'C:\Users\anshu\OneDrive\Desktop\sentiment-analysis-nlp\models\sentiment_model.pkl')
tfidf = joblib.load(r'C:\Users\anshu\OneDrive\Desktop\sentiment-analysis-nlp\models\tfidf_vectorizer.pkl')

lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# Same cleaning function as before
def clean_text(text):
    text = re.sub(r'<.*?>', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = text.lower()
    words = text.split()
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
    return ' '.join(words)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    confidence = None
    user_input = ''

    if request.method == 'POST':
        user_input = request.form['review']
        cleaned = clean_text(user_input)
        vectorized = tfidf.transform([cleaned])
        prediction = model.predict(vectorized)[0]
        proba = model.predict_proba(vectorized)[0]
        confidence = round(max(proba) * 100, 2)
        result = '🟢 Positive' if prediction == 1 else '🔴 Negative'

    return render_template('index.html',
                           result=result,
                           confidence=confidence,
                           user_input=user_input)

if __name__ == '__main__':
    app.run(debug=True)