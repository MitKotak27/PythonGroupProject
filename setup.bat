@echo off
cd /d "%~dp0"

echo Creating virtual environment...
if not exist venv (
    python -m venv venv
    if errorlevel 1 (
        echo.
        echo ERROR: Python could not create the venv. Install Python 3.11+ from python.org
        echo and tick "Add Python to PATH", then run this file again.
        pause
        exit /b 1
    )
)

call venv\Scripts\activate

echo Installing packages...
python -m pip install -r requirements.txt

echo Training the model...
python train.py

echo Running tests...
python -m pytest -v

echo.
echo Starting the server. Open http://127.0.0.1:8000 in your browser.
echo Press Ctrl+C in this window to stop it.
start "" http://127.0.0.1:8000
uvicorn app:app --reload
pause
