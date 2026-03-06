import joblib
import numpy as np
import os

# ── LOAD SAVED MODEL ──
model = joblib.load("model/job_predictor_model.pkl")
vectorizer = joblib.load("model/tfidf_vectorizer.pkl")
le = joblib.load("model/label_encoder.pkl")

def predict_jobs(user_skills):
    # Convert skills list to text
    skills_text = " ".join(user_skills).lower()

    # Vectorize
    X = vectorizer.transform([skills_text])

    # Predict probabilities for all jobs
    probabilities = model.predict_proba(X)[0]

    # Get top 3 job indices
    top3_indices = np.argsort(probabilities)[::-1][:3]

    # Build results
    results = []
    for idx in top3_indices:
        job_title = le.inverse_transform([idx])[0]
        match_score = round(probabilities[idx] * 100, 1)
        results.append({
            "job_title": job_title,
            "match_score": match_score
        })

    return results