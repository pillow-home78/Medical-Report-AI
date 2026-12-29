import json
import os
import re

# ==========================================
# STEP 1: Set file paths
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_FILE = os.path.join(BASE_DIR, "extracted_parameters.json")
OUTPUT_FILE = os.path.join(BASE_DIR, "analyzed_parameters.json")


# ==========================================
# STEP 2: Read extracted parameters
# ==========================================

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    results = json.load(file)


# ==========================================
# STEP 3: Convert text into a number
# ==========================================

def convert_number(text):
    try:
        cleaned_text = str(text).replace(",", "").strip()
        return float(cleaned_text)
    except (ValueError, TypeError):
        return None


# ==========================================
# STEP 4: Analyze one parameter
# ==========================================

def analyze_result(value, reference_range):

    # Missing information
    if not value or not reference_range:
        return "UNKNOWN"

    value = convert_number(value)

    if value is None:
        return "UNKNOWN"

    reference_range = str(reference_range).strip()

    # Handle ranges such as 13.0 - 17.0
    match = re.fullmatch(
        r"([0-9,.]+)\s*-\s*([0-9,.]+)",
        reference_range
    )

    if match:
        lower = convert_number(match.group(1))
        upper = convert_number(match.group(2))

        if lower is None or upper is None or lower > upper:
            return "UNKNOWN"

        if value < lower:
            return "LOW"

        elif value > upper:
            return "HIGH"

        else:
            return "NORMAL"

    # Handle one-sided ranges such as < 200 or > 40
    match = re.fullmatch(
        r"([<>])\s*([0-9,.]+)",
        reference_range
    )

    if match:
        operator = match.group(1)
        limit = convert_number(match.group(2))

        if limit is None:
            return "UNKNOWN"

        if operator == "<":
            return "NORMAL" if value < limit else "HIGH"

        if operator == ">":
            return "NORMAL" if value > limit else "LOW"

    # Unknown or unsupported reference range format
    return "UNKNOWN"


# ==========================================
# STEP 5: Analyze all parameters
# ==========================================

analyzed_results = []

for result in results:

    status = analyze_result(
        result.get("value", ""),
        result.get("reference_range", "")
    )

    analyzed_result = {
        "parameter": result.get("parameter", "Unknown"),
        "value": result.get("value", ""),
        "unit": result.get("unit", ""),
        "reference_range": result.get("reference_range", ""),
        "status": status
    }

    analyzed_results.append(analyzed_result)


# ==========================================
# STEP 6: Display analysis
# ==========================================

print("\n===== MEDICAL REPORT ANALYSIS =====\n")

for result in analyzed_results:

    print("Parameter:", result["parameter"])
    print("Value:", result["value"], result["unit"])
    print("Reference Range:", result["reference_range"] or "Not available")
    print("Status:", result["status"])
    print("-----------------------------")


# ==========================================
# STEP 7: Save analysis results
# ==========================================

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(analyzed_results, file, indent=4)

print("\nAnalysis results saved successfully!")
print("File:", OUTPUT_FILE)