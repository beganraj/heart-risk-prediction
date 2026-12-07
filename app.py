import json
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, flash, redirect, render_template, request, url_for

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "heart_model.joblib"
METRICS_PATH = BASE_DIR / "model" / "metrics.json"

app = Flask(__name__)
app.secret_key = "heart-risk-assessment-dev-key"

model = joblib.load(MODEL_PATH)

with open(METRICS_PATH, "r", encoding="utf-8") as f:
    MODEL_METRICS = json.load(f)

AGE_CATEGORIES = [
    "18-24",
    "25-29",
    "30-34",
    "35-39",
    "40-44",
    "45-49",
    "50-54",
    "55-59",
    "60-64",
    "65-69",
    "70-74",
    "75-79",
    "80 or older",
]

SEX_OPTIONS = ["Female", "Male"]

RACE_OPTIONS = [
    "American Indian/Alaskan Native",
    "Asian",
    "Black",
    "Hispanic",
    "Other",
    "White",
]

DIABETIC_OPTIONS = [
    "No",
    "No, borderline diabetes",
    "Yes",
    "Yes (during pregnancy)",
]

GEN_HEALTH_OPTIONS = [
    "Excellent",
    "Very good",
    "Good",
    "Fair",
    "Poor",
]

YES_NO_OPTIONS = ["No", "Yes"]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "GET":
        return render_template(
            "predict.html",
            age_categories=AGE_CATEGORIES,
            sex_options=SEX_OPTIONS,
            race_options=RACE_OPTIONS,
            diabetic_options=DIABETIC_OPTIONS,
            gen_health_options=GEN_HEALTH_OPTIONS,
            yes_no_options=YES_NO_OPTIONS,
        )

    try:
        bmi = float(request.form.get("BMI", ""))
        physical_health = float(request.form.get("PhysicalHealth", ""))
        mental_health = float(request.form.get("MentalHealth", ""))
        sleep_time = float(request.form.get("SleepTime", ""))
    except ValueError:
        flash("Please enter valid numeric values for BMI, health days, and sleep time.", "error")
        return redirect(url_for("predict"))

    if not (10.0 <= bmi <= 100.0):
        flash("BMI must be between 10 and 100.", "error")
        return redirect(url_for("predict"))
    if not (0.0 <= physical_health <= 30.0 and 0.0 <= mental_health <= 30.0):
        flash("Physical and mental health days must be between 0 and 30.", "error")
        return redirect(url_for("predict"))
    if not (1.0 <= sleep_time <= 24.0):
        flash("Sleep time must be between 1 and 24 hours.", "error")
        return redirect(url_for("predict"))

    input_data = {
        "BMI": bmi,
        "Smoking": request.form.get("Smoking", "No"),
        "AlcoholDrinking": request.form.get("AlcoholDrinking", "No"),
        "Stroke": request.form.get("Stroke", "No"),
        "PhysicalHealth": physical_health,
        "MentalHealth": mental_health,
        "DiffWalking": request.form.get("DiffWalking", "No"),
        "Sex": request.form.get("Sex", "Female"),
        "AgeCategory": request.form.get("AgeCategory", "18-24"),
        "Race": request.form.get("Race", "White"),
        "Diabetic": request.form.get("Diabetic", "No"),
        "PhysicalActivity": request.form.get("PhysicalActivity", "Yes"),
        "GenHealth": request.form.get("GenHealth", "Good"),
        "SleepTime": sleep_time,
        "Asthma": request.form.get("Asthma", "No"),
        "KidneyDisease": request.form.get("KidneyDisease", "No"),
        "SkinCancer": request.form.get("SkinCancer", "No"),
    }

    input_df = pd.DataFrame([input_data])
    probability = float(model.predict_proba(input_df)[0][1])
    risk_pct = round(probability * 100, 1)

    if risk_pct < 30:
        risk_level = "Low Risk"
        risk_class = "low"
        result_image = "okay.jpeg"
        summary_text = (
            "Your estimated probability of heart disease is relatively low based on the provided health indicators."
        )
    elif risk_pct < 60:
        risk_level = "Moderate Risk"
        risk_class = "moderate"
        result_image = "okay.jpeg"
        summary_text = (
            "Your estimated probability of heart disease is moderate. Consider discussing lifestyle and preventive screening with a clinician."
        )
    else:
        risk_level = "Elevated Risk"
        risk_class = "high"
        result_image = "bad.jpg"
        summary_text = (
            "Your estimated probability of heart disease is elevated. Please consult a healthcare professional for a thorough clinical evaluation."
        )

    return render_template(
        "result.html",
        risk_pct=risk_pct,
        risk_level=risk_level,
        risk_class=risk_class,
        result_image=result_image,
        summary_text=summary_text,
        input_data=input_data,
    )


@app.route("/about")
def about():
    return render_template("about.html", metrics=MODEL_METRICS)


if __name__ == "__main__":
    app.run(debug=True)
