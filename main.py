import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import re

# Download necessary NLTK resources (only needs to be done once)
try:
    stopwords.words('english')
except LookupError:
    import nltk
    nltk.download('stopwords')
try:
    PorterStemmer()
except LookupError:
    import nltk
    nltk.download('punkt')

# Sample email data (replace with your actual dataset)
data = {
    'subject': [
        "Urgent: Claim your prize now!",
        "Meeting agenda for tomorrow",
        "Limited time offer: Discount on shoes",
        "Project update: Status report",
        "Congratulations! You've won a free trip",
        "Re: Invoice #12345",
        "Important information regarding your account",
        "Earn money from home!",
        "Team lunch next week",
        "Exclusive deal: Get rich quick!"
    ],
    'is_spam': [1, 0, 1, 0, 1, 0, 0, 1, 0, 1]  # 1 for spam, 0 for not spam
}

df = pd.DataFrame(data)

# 1. Text Preprocessing
def preprocess_text(text):
    text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
    text = text.lower()  # Lowercase
    stop_words = set(stopwords.words('english'))
    words = text.split()
    words = [w for w in words if not w in stop_words]  # Remove stop words
    stemmer = PorterStemmer()
    words = [stemmer.stem(w) for w in words]  # Stemming
    return " ".join(words)

df['processed_subject'] = df['subject'].apply(preprocess_text)

# 2. Feature Extraction (TF-IDF)
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['processed_subject'])
y = df['is_spam']

# 3. Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Model Training (Naive Bayes)
model = MultinomialNB()
model.fit(X_train, y_train)

# 5. Model Evaluation
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")
print(classification_report(y_test, y_pred))

# 6. Prediction Example (Optional)
new_email_subject = "Claim your free gift today!"
processed_subject = preprocess_text(new_email_subject)
new_email_vector = vectorizer.transform([processed_subject])
prediction = model.predict(new_email_vector)[0]

if prediction == 1:
    print(f"'{new_email_subject}' is predicted as SPAM.")
else:
    print(f"'{new_email_subject}' is predicted as NOT SPAM.")