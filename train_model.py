import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

print("Loading smart dataset...")

# ── LOAD OUR SMART DATASET ──
df = pd.read_csv("data/smart_jobs.csv")

print(f"Total rows: {len(df)}")
print(f"Job titles: {df['title'].unique().tolist()}")

# ── PREPARE FEATURES ──
# Replace semicolons with spaces for TF-IDF
df["skills_text"] = df["user_skills"].str.replace(";", " ").str.lower()

# ── ENCODE LABELS ──
le = LabelEncoder()
df["job_label"] = le.fit_transform(df["title"])

# ── TF-IDF VECTORIZATION ──
print("Vectorizing skills...")
vectorizer = TfidfVectorizer(max_features=500, ngram_range=(1, 2))
X = vectorizer.fit_transform(df["skills_text"])
y = df["job_label"]

# ── TRAIN TEST SPLIT ──
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ── TRAIN MODEL ──
print("Training Logistic Regression model...")
model = LogisticRegression(max_iter=1000, random_state=42, C=5)
model.fit(X_train, y_train)

# ── EVALUATE ──
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel Accuracy: {round(accuracy * 100, 2)}%")
print("\nDetailed Report:")
print(classification_report(le.inverse_transform(y_test), 
      le.inverse_transform(y_pred)))

# ── SAVE MODEL ──
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/job_predictor_model.pkl")
joblib.dump(vectorizer, "model/tfidf_vectorizer.pkl")
joblib.dump(le, "model/label_encoder.pkl")

print("Model saved successfully in model/ folder!")