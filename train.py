import csv
from model import train
from departments import count_placeholders


def load(path="complaints.csv"):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [r["text"] for r in rows], [r["department"] for r in rows]


if __name__ == "__main__":
    texts, labels = load()
    train(texts, labels)
    print(f"Trained on {len(texts)} complaints. Saved model.joblib")

    missing = count_placeholders()
    if missing:
        print(f"Note: {missing} contact fields still say 'ADD ...'. Fill them in departments.json.")
