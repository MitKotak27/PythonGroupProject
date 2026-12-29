# Grievance Auto-Router

A Python web application that reads citizen complaints, predicts the government
department responsible, shows that department's contact people, and saves every
result for review.

## Features

- Routes each complaint to Roads, Water, or Electricity using TF-IDF and a linear SVM
- Splits one message that contains several complaints and routes each part
- Marks low-confidence predictions as **Needs Review** and keeps the best guess
- Shows contact details (name, designation, phone, email, office, hours) for each department
- Browser interface with results, a department directory, and recent history
- REST API with interactive documentation at `/docs`
- SQLite history log and automated tests with pytest

## Quick start

### Windows
Double-click `setup.bat`. It creates the virtual environment, installs the
packages, trains the model, runs the tests, and starts the server.

### Mac / Linux
```bash
./setup.sh
```

Then open **http://127.0.0.1:8001** in your browser (or the address shown in the terminal).

## Manual setup

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
python train.py
python -m pytest -v
python -m uvicorn app:app --reload --port 8001
```

## API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Web interface |
| POST | `/complaints` | Route one message (may contain several complaints) |
| POST | `/complaints/batch` | Route a list of messages |
| GET | `/complaints/history?limit=50` | Recent saved results |
| GET | `/departments` | All department contact details |
| GET | `/docs` | Interactive API documentation |

Example request:
```json
{"text": "No electricity in our street since morning. Pothole near the bus stop"}
```

## Project structure

```
app.py              FastAPI routes and homepage
model.py            TF-IDF + LinearSVC training and prediction
train.py            Trains the model from complaints.csv
splitter.py         Splits one message into separate complaints
storage.py          Saves and reads results (SQLite)
departments.py      Loads department contacts
departments.json    Department names and contact people (edit this)
complaints.csv      Labeled training examples (text, department)
static/index.html   Web interface (HTML, CSS, JavaScript)
tests/              Automated tests
evaluation/         Accuracy evaluation script and unseen test set
setup.bat / setup.sh  One-step setup for Windows / Mac and Linux
```

## Evaluation

| Test | Accuracy |
|---|---|
| Leave-one-out on 24 training complaints | 83.3% |
| 15 unseen complaints | 73.3% |

Run the evaluation with:
```bash
cd evaluation
python evaluate.py
```

## Updating data

- **Add training examples:** add rows to `complaints.csv` (`text,department`), then run `python train.py`.
- **Update contacts:** edit `departments.json` and restart the server.

## Limitations

- Small training set (24 examples); accuracy will improve with more labeled data.
- English only; Hindi and Gujarati support is future work.
- No login yet; anyone who can reach the server can view the history.
- Contact details in the repository are placeholders and must be replaced before real use.
