import csv
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.metrics import accuracy_score, classification_report

def load(p):
    rows = list(csv.DictReader(open(p, encoding="utf-8")))
    return [r["text"] for r in rows], [r["department"] for r in rows]

X, y = load("complaints.csv")
X, y = np.array(X), np.array(y)
make = lambda: make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), LinearSVC())

print("=== 1. Leave-one-out on 24 training complaints ===")
pred = cross_val_predict(make(), X, y, cv=LeaveOneOut())
print("Accuracy:", round(accuracy_score(y, pred), 3), "n =", len(y))
print(classification_report(y, pred, digits=3, zero_division=0))

print("=== 2. Held-out test set (15 unseen complaints) ===")
Xt, yt = load("heldout.csv"); yt = np.array(yt)
model = make().fit(X, y)
pt = np.array(model.predict(Xt))
print("Accuracy:", round(accuracy_score(yt, pt), 3), "n =", len(yt))
print(classification_report(yt, pt, digits=3, zero_division=0))
for t, a, p in zip(Xt, yt, pt):
    if a != p: print("WRONG:", t, "| true:", a, "| predicted:", p)

print("=== 3. Review threshold on held-out set ===")
scores = model.decision_function(Xt).max(axis=1)
for thr in [-0.2, 0.0, 0.2, 0.4]:
    routed = scores >= thr
    acc_routed = accuracy_score(yt[routed], pt[routed]) if routed.any() else float("nan")
    print(f"MIN_SCORE={thr:+.1f}  routed={routed.sum()}/{len(yt)}  accuracy_of_routed={acc_routed:.3f}")
