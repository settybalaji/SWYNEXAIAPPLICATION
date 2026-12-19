"""Train a simple spam classifier: TF-IDF features + Logistic Regression."""
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

df = pd.read_csv("data/messages.csv")
X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label"], test_size=0.25, random_state=42, stratify=df["label"]
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(lowercase=True, stop_words="english", ngram_range=(1, 2))),
    ("clf", LogisticRegression(max_iter=1000)),
])
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Classification report:\n", classification_report(y_test, pred))
print("Confusion matrix (rows = true, cols = predicted):\n", confusion_matrix(y_test, pred))

joblib.dump(model, "model/spam_model.joblib")
print("Saved model to model/spam_model.joblib")
