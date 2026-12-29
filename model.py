import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import make_pipeline

# Complaints scoring below this are sent to a human instead of being routed.
MIN_SCORE = 0.0
REVIEW_LABEL = "Needs Review"


def train(texts, labels, path="model.joblib"):
    pipe = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), LinearSVC())
    pipe.fit(texts, labels)
    joblib.dump(pipe, path)


def predict_many(texts, path="model.joblib"):
    pipe = joblib.load(path)
    labels = pipe.predict(texts)
    scores = np.atleast_2d(pipe.decision_function(texts))
    best = scores.max(axis=1)

    results = []
    for text, label, score in zip(texts, labels, best):
        score = round(float(score), 3)
        confident = score >= MIN_SCORE
        results.append({
            "text": text,
            "department": str(label) if confident else REVIEW_LABEL,
            "suggested_department": str(label),
            "score": score,
            "status": "routed" if confident else "needs_review",
        })
    return results


def predict(text, path="model.joblib"):
    return predict_many([text], path)[0]
