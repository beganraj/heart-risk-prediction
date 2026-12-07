# Cardiac Risk Assessment System (Flask)

A clean Flask + HTML + CSS + JavaScript web application for heart disease risk estimation, rebuilt from a legacy Streamlit prototype.

## Preview

![Cardiac Risk Assessment home page](static/images/app-home.png)

## Setup

1. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Train the model (generates `model/heart_model.joblib` and `model/metrics.json`):
   ```powershell
   python train_model.py
   ```
4. Run the Flask app:
   ```powershell
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

## Disclaimer

This tool is for educational and informational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment.
