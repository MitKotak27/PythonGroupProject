import os
from collections import Counter
from typing import List

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from model import predict_many
from splitter import split_complaints
from storage import save_results, recent
from departments import contact_for, load_departments

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = FastAPI(title="Grievance Auto-Router")


class Complaint(BaseModel):
    text: str


class Batch(BaseModel):
    texts: List[str]


def route_texts(texts):
    complaints = []
    for text in texts:
        parts = split_complaints(text)
        complaints.extend(parts if parts else [text.strip()])
    results = predict_many(complaints)
    for r in results:
        r["contact"] = contact_for(r["department"])
    save_results(results)
    summary = dict(Counter(r["department"] for r in results))
    return {"count": len(results), "summary": summary, "results": results}


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(os.path.join(BASE_DIR, "static", "index.html"))


@app.post("/complaints")
def route_one(complaint: Complaint):
    return route_texts([complaint.text])


@app.post("/complaints/batch")
def route_batch(batch: Batch):
    return route_texts(batch.texts)


@app.get("/complaints/history")
def history(limit: int = 50):
    return recent(limit)


@app.get("/departments")
def departments():
    return load_departments()
