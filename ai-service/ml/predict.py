import os
import joblib
import pandas as pd


# ============================================================
# MODEL
# ============================================================

MODEL_FILE = os.path.join(
    "ml",
    "model",
    "health_model.pkl"
)


# ============================================================
# FEATURES
# ============================================================

FEATURES = [
    "Hemoglobin",
    "WBC",
    "Platelets",
    "Glucose",
    "HbA1c",
    "HDL",
    "Total_Cholesterol",
    "LDL",
    "Creatinine",
    "Albumin",
    "ALT",
    "AST",
    "Bilirubin",
    "Calcium"
]


# ============================================================
# LOAD MODEL
# ============================================================

def load_model():

    if not os.path.exists(MODEL_FILE):

        raise FileNotFoundError(
            f"Model not found: {MODEL_FILE}"
        )

    return joblib.load(MODEL_FILE)


# ============================================================
# PREDICT
# ============================================================

def predict_report(report_data):

    model = load_model()

    # Create dataframe
    input_data = pd.DataFrame(
        [report_data]
    )

    # Make sure all required features exist
    for feature in FEATURES:

        if feature not in input_data.columns:
            input_data[feature] = None

    # Keep correct order
    input_data = input_data[FEATURES]

    # Convert values to numeric
    for feature in FEATURES:

        input_data[feature] = pd.to_numeric(
            input_data[feature],
            errors="coerce"
        )

    # Fill missing values
    input_data = input_data.fillna(
        input_data.median()
    )

    # If median is unavailable, use 0
    input_data = input_data.fillna(0)

    # Prediction
    prediction = model.predict(
        input_data
    )[0]

    # Probability
    probabilities = model.predict_proba(
        input_data
    )[0]

    probability = max(
        probabilities
    )

    if prediction == 0:
        status = "NORMAL_PATTERN"
    else:
        status = "ABNORMAL_PATTERN"

    return {
        "prediction": int(prediction),
        "status": status,
        "confidence": round(
            float(probability) * 100,
            2
        )
    }


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    sample_report = {

        "Hemoglobin": 10.2,
        "WBC": 7500,
        "Platelets": 150000,
        "Glucose": 160,
        "HbA1c": 6.8,
        "HDL": 38,
        "Total_Cholesterol": 220,
        "LDL": 145,
        "Creatinine": 1.0,
        "Albumin": 4.2,
        "ALT": 30,
        "AST": 28,
        "Bilirubin": 0.8,
        "Calcium": 9.4
    }

    result = predict_report(
        sample_report
    )

    print("\n" + "=" * 55)
    print("ML PREDICTION")
    print("=" * 55)

    print(f"\nPrediction : {result['prediction']}")
    print(f"Status     : {result['status']}")
    print(f"Confidence : {result['confidence']}%")