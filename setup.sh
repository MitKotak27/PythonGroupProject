#!/bin/bash
cd "$(dirname "$0")" || exit 1

echo "Creating virtual environment..."
if [ ! -d venv ]; then
    python3 -m venv venv || { echo "ERROR: install Python 3.11+ first."; exit 1; }
fi

source venv/bin/activate

echo "Installing packages..."
python -m pip install -r requirements.txt

echo "Training the model..."
python train.py

echo "Running tests..."
python -m pytest -v

echo ""
echo "Starting the server. Open http://127.0.0.1:8000 in your browser."
echo "Press Ctrl+C to stop it."
uvicorn app:app --reload
