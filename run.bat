@echo off
REM Quick Start Script for SMS Spam Classifier

echo.
echo ========================================
echo SMS Spam Classifier - Quick Start
echo ========================================
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt -q

REM Train model if not exists
if not exist "spam_model.pkl" (
    echo.
    echo Training model (this may take a minute)...
    python train_model.py
) else (
    echo Model already trained!
)

REM Run Streamlit app
echo.
echo Starting Streamlit app...
echo Opening browser at http://localhost:8501
echo Press Ctrl+C to stop the application
echo.

streamlit run spam_classifer.py

pause
