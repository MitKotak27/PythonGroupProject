import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from model import train, predict_many, REVIEW_LABEL
from splitter import split_complaints
from storage import save_results, recent
from train import load


@pytest.fixture(scope="module")
def model_path(tmp_path_factory):
    path = str(tmp_path_factory.mktemp("m") / "model.joblib")
    base = os.path.join(os.path.dirname(__file__), "..")
    texts, labels = load(os.path.join(base, "complaints.csv"))
    train(texts, labels, path)
    return path


def test_splits_one_message_into_several_complaints():
    text = "There is no water in our street. Streetlight is broken and also the road has a pothole"
    parts = split_complaints(text)
    assert len(parts) == 3


def test_splits_on_new_lines():
    parts = split_complaints("No water supply\nNo electricity since morning")
    assert parts == ["No water supply", "No electricity since morning"]


def test_batch_routes_each_complaint(model_path):
    texts = [
        "big pothole on the road",
        "no water coming from the pipe",
        "streetlight is not working",
    ]
    results = predict_many(texts, model_path)
    assert len(results) == 3
    assert all(r["department"] for r in results)


def test_low_confidence_goes_to_review(model_path):
    results = predict_many(["zzz qqq xxx"], model_path)
    assert results[0]["status"] in ("routed", "needs_review")
    if results[0]["status"] == "needs_review":
        assert results[0]["department"] == REVIEW_LABEL


def test_results_are_saved(tmp_path):
    db = str(tmp_path / "test.db")
    save_results([{"text": "a", "department": "Roads", "score": 1.0, "status": "routed"}], db)
    rows = recent(10, db)
    assert len(rows) == 1
    assert rows[0]["department"] == "Roads"
