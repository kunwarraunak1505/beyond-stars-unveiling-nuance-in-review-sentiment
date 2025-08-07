import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import nltk

# Download necessary NLTK data (only needs to be done once)
try:
    stop_words = stopwords.words('english')
    lemmatizer = WordNetLemmatizer()
except LookupError as e:
    print(f"Error: {e}. Please download the required NLTK data using nltk.download('punkt') and nltk.download('wordnet') and nltk.download('stopwords')")
    exit(1)


# Sample data (replace with your actual data)
data = {
    'review': [
        "This product is absolutely amazing! I'm so happy with it.",
        "I hated this product. It's terrible and broke after a week.",
        "It's okay, nothing special.  A bit overpriced.",
        "I'm feeling frustrated with the poor customer service.",
        "I love the design, but the functionality is lacking.",
        "This is a great product! I highly recommend it.",
        "I'm disappointed with the quality. It's not what I expected.",
        "The product is decent, but could use some improvements.",
        "I'm feeling anxious about using this product.",
        "I'm very excited about this new purchase!"
    ],
    'sentiment': [
        'positive', 'negative', 'neutral', 'frustrated', 'mixed', 'positive', 'negative', 'neutral', 'anxious', 'excited'
    ]
}

df = pd.DataFrame(data)

# Preprocessing
def preprocess_text(text):
    text = text.lower()
    words = nltk.word_tokenize(text)
    words = [word for word in words if word.isalnum() and word not in stop_words]
    words = [lemmatizer.lemmatize(word) for word in words]
    return ' '.join(words)

df['processed_review'] = df['review'].apply(preprocess_text)

# Feature extraction
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['processed_review'])
y = df['sentiment']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model training
model = LogisticRegression(max_iter=1000) # Increased max_iter to ensure convergence
model.fit(X_train, y_train)

# Prediction and evaluation
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))