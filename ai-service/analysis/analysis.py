import json


def classify_result(value, low, high):
    if value < low:
        return "LOW"
    elif value > high:
        return "HIGH"
    else:
        return "NORMAL"


# Reference ranges
reference_ranges = {
    "Hemoglobin": {
        "low": 12.0,
        "high": 16.0
    },
    "WBC": {
        "low": 4000,
        "high": 11000
    },
    "Platelets": {
        "low": 150000,
        "high": 450000
    },
    "Glucose": {
        "low": 70,
        "high": 140
    }
}


# Input data
report_data = {
    "Hemoglobin": 10.2,
    "WBC": 7500,
    "Platelets": 150000,
    "Glucose": 160
}


# Analysis
def analyze_report(report_data, reference_ranges):
    results = {}

    for parameter, value in report_data.items():

        # Check if reference range is available
        if parameter not in reference_ranges:
            results[parameter] = {
                "value": value,
                "status": "UNKNOWN"
            }
            continue

        low = reference_ranges[parameter]["low"]
        high = reference_ranges[parameter]["high"]

        results[parameter] = {
            "value": value,
            "status": classify_result(value, low, high)
        }

    return results


# Generate results
results = analyze_report(report_data, reference_ranges)

# Print JSON output
print(json.dumps(results, indent=4))