import math
from pathlib import Path

import joblib
import pandas as pd


CURRENT_DIR = Path(__file__).resolve().parent
MODEL_FILE = CURRENT_DIR / "model" / "health_model.pkl"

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
    "Calcium",
]


def _extract_report_information(
    report_data,
    reference_ranges=None,
    patient_info=None,
):
    report_data = report_data or {}

    extracted_values = {}
    extracted_ranges = report_data.get(
        "_reference_ranges",
        report_data.get("reference_ranges", {}),
    )
    extracted_patient_info = report_data.get(
        "_patient_info",
        report_data.get("patient_info", {}),
    )

    if not isinstance(extracted_ranges, dict):
        extracted_ranges = {}

    if not isinstance(extracted_patient_info, dict):
        extracted_patient_info = {}

    if reference_ranges:
        extracted_ranges = {
            **extracted_ranges,
            **reference_ranges,
        }

    if patient_info:
        extracted_patient_info = {
            **extracted_patient_info,
            **patient_info,
        }

    for feature in FEATURES:
        if feature not in report_data:
            continue

        raw_value = report_data[feature]

        if isinstance(raw_value, dict):
            if (
                feature not in extracted_ranges
                and raw_value.get("reference_range") is not None
            ):
                extracted_ranges[feature] = raw_value["reference_range"]

            raw_value = raw_value.get("value")

        try:
            numeric_value = float(raw_value)

            if math.isfinite(numeric_value):
                extracted_values[feature] = numeric_value

        except (ValueError, TypeError):
            continue

    return (
        extracted_values,
        extracted_ranges,
        extracted_patient_info,
    )


def _normalise_range(raw_range):
    if raw_range is None:
        return None

    if isinstance(raw_range, dict):
        low = raw_range.get("low", raw_range.get("min"))
        high = raw_range.get("high", raw_range.get("max"))

        try:
            low = float(low) if low is not None else None
            high = float(high) if high is not None else None

            if low is None and high is None:
                return None

            return {"low": low, "high": high}

        except (ValueError, TypeError):
            return None

    if isinstance(raw_range, (list, tuple)) and len(raw_range) == 2:
        try:
            return {
                "low": float(raw_range[0]),
                "high": float(raw_range[1]),
            }
        except (ValueError, TypeError):
            return None

    if isinstance(raw_range, str):
        import re

        match = re.search(
            r"(-?\d+(?:\.\d+)?)\s*[-–to]+\s*(-?\d+(?:\.\d+)?)",
            raw_range,
            re.IGNORECASE,
        )

        if match:
            return {
                "low": float(match.group(1)),
                "high": float(match.group(2)),
            }

        match = re.search(
            r"(?:below|less than|under)\s*(-?\d+(?:\.\d+)?)",
            raw_range,
            re.IGNORECASE,
        )

        if match:
            return {
                "low": None,
                "high": float(match.group(1)),
            }

        match = re.search(
            r"(?:above|greater than|over)\s*(-?\d+(?:\.\d+)?)",
            raw_range,
            re.IGNORECASE,
        )

        if match:
            return {
                "low": float(match.group(1)),
                "high": None,
            }

    return None


def _classify_value(value, reference_range):
    if not reference_range:
        return "UNDETERMINED"

    low = reference_range.get("low")
    high = reference_range.get("high")

    if low is not None and value < low:
        return "LOW"

    if high is not None and value > high:
        return "HIGH"

    return "NORMAL"


def analyze_parameters(
    report_data,
    reference_ranges=None,
    patient_info=None,
):
    values, ranges, patient = _extract_report_information(
        report_data,
        reference_ranges,
        patient_info,
    )

    results = {}

    for parameter, value in values.items():
        normalized_range = _normalise_range(
            ranges.get(parameter)
        )

        status = _classify_value(
            value,
            normalized_range,
        )

        raw = report_data.get(parameter)
        unit = raw.get("unit") if isinstance(raw, dict) else None

        if not unit:
            units = report_data.get("_units", {})
            if isinstance(units, dict):
                unit = units.get(parameter)

        results[parameter] = {
            "value": value,
            "unit": unit,
            "status": status,
            "reference_range": normalized_range,
            "range_source": (
                "Patient report"
                if normalized_range is not None
                else "No applicable report range available"
            ),
        }

    return results


def load_model():
    if not MODEL_FILE.exists():
        raise FileNotFoundError(
            f"Model not found: {MODEL_FILE}"
        )

    return joblib.load(MODEL_FILE)


def ml_prediction(report_data):
    values, _, _ = _extract_report_information(report_data)

    missing_features = [
        feature
        for feature in FEATURES
        if feature not in values
    ]

    if missing_features:
        return {
            "prediction": None,
            "status": "INSUFFICIENT_DATA",
            "confidence": None,
            "missing_features": missing_features,
            "note": (
                "ML prediction skipped because required "
                "input features are missing."
            ),
        }

    try:
        model = load_model()

        input_data = pd.DataFrame(
            [[values[feature] for feature in FEATURES]],
            columns=FEATURES,
        )

        prediction = model.predict(input_data)[0]

        confidence = None

        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(input_data)[0]
            confidence = round(
                float(max(probabilities)) * 100,
                2,
            )

        return {
            "prediction": int(prediction),
            "status": (
                "NORMAL_PATTERN"
                if prediction == 0
                else "ABNORMAL_PATTERN"
            ),
            "confidence": confidence,
            "note": (
                "Experimental ML output only. It is not a "
                "clinical diagnosis or clinically validated "
                "diagnostic confidence."
            ),
        }

    except Exception as exc:
        return {
            "prediction": None,
            "status": "MODEL_ERROR",
            "confidence": None,
            "note": str(exc),
        }


def analyze_report(
    report_data,
    reference_ranges=None,
    patient_info=None,
):
    report_data = report_data or {}

    parameters = analyze_parameters(
        report_data,
        reference_ranges,
        patient_info,
    )

    _, _, extracted_patient_info = _extract_report_information(
        report_data,
        reference_ranges,
        patient_info,
    )

    ml_results = ml_prediction(report_data)

    return {
        "parameters": parameters,
        "patient_info": extracted_patient_info,
        "ml_prediction": ml_results,
    }


if __name__ == "__main__":
    sample_report = {
        "Hemoglobin": {"value": 10.2, "unit": "g/dL"},
        "Glucose": {"value": 160, "unit": "mg/dL"},
        "_reference_ranges": {
            "Hemoglobin": {"low": 12, "high": 16},
        },
    }

    import json

    print(
        json.dumps(
            analyze_report(sample_report),
            indent=4,
        )
    )