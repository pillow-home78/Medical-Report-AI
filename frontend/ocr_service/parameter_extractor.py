# import json
# import re
# import os

# # ==========================================
# # STEP 1: FILE PATHS
# # ==========================================

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# INPUT_FILE = os.path.join(BASE_DIR, "cleaned_text.txt")
# OUTPUT_FILE = os.path.join(BASE_DIR, "extracted_parameters.json")


# # ==========================================
# # STEP 2: READ CLEANED TEXT
# # ==========================================

# with open(INPUT_FILE, "r", encoding="utf-8") as file:
#     lines = [
#         line.strip()
#         for line in file
#         if line.strip()
#     ]


# # ==========================================
# # STEP 3: PARAMETER CONFIGURATION
# # ==========================================

# parameters = [
#     "Hemoglobin (Hb)",
#     "Total WBC Count",
#     "RBC Count",
#     "Hematocrit (HCT)",
#     "MCV",
#     "Platelet Count",
#     "Fasting Blood Sugar",
#     "Urea",
#     "Creatinine",
#     "Uric Acid",
#     "Total Cholesterol",
#     "Triglycerides",
#     "HDL Cholesterol",
#     "LDL Cholesterol"
# ]

# units = [
#     "g/dL",
#     "million/uL",
#     "/uL",
#     "mg/dL",
#     "%"
# ]


# # ==========================================
# # STEP 4: HELPER FUNCTIONS
# # ==========================================

# def is_number(text):
#     return bool(
#         re.fullmatch(r"[0-9,]+(?:\.[0-9]+)?", text.strip())
#     )


# def is_range(text):
#     return bool(
#         re.fullmatch(
#             r"[<>]?\s*[0-9,.]+\s*-\s*[0-9,.]+",
#             text.strip()
#         )
#     )


# def normalize_unit(text):
#     corrections = {
#         "gldL": "g/dL",
#         "luL": "/uL",
#         "Zul": "/uL",
#         "millionluL": "million/uL"
#     }

#     return corrections.get(text, text)


# # ==========================================
# # STEP 5: EXTRACT EACH PARAMETER
# # ==========================================

# results = []

# for index, parameter in enumerate(parameters):

#     matching_indexes = [
#         i for i, line in enumerate(lines)
#         if line.casefold() == parameter.casefold()
#     ]

#     if not matching_indexes:
#         continue

#     start = matching_indexes[0]

#     # Find the next parameter
#     next_starts = []

#     for next_parameter in parameters:
#         for i, line in enumerate(lines):
#             if (
#                 i > start
#                 and line.casefold() == next_parameter.casefold()
#             ):
#                 next_starts.append(i)
#                 break

#     end = min(next_starts) if next_starts else len(lines)

#     block = lines[start + 1:end]

#     value = ""
#     unit = ""
#     reference_range = ""

#     # --------------------------------------
#     # Find the result value
#     # --------------------------------------

#     for line in block:
#         if is_number(line):
#             value = line
#             break

#     # --------------------------------------
#     # Find the unit
#     # --------------------------------------

#     for line in block:
#         corrected = normalize_unit(line)

#         if corrected in units:
#             unit = corrected
#             break

#     # --------------------------------------
#     # Find reference range
#     # --------------------------------------

#     if value and value in block:

#         value_index = block.index(value)
#         remaining = block[value_index + 1:]

#         # Skip the unit immediately after the value.
#         if remaining and normalize_unit(remaining[0]) in units:
#             remaining = remaining[1:]

#         # First check for a complete range.
#         for line in remaining:
#             if is_range(line):
#                 reference_range = line
#                 break

#         # If range is split across two lines,
#         # combine the two numeric limits.
#         if not reference_range:

#             numeric_lines = [
#                 line for line in remaining
#                 if is_number(line)
#             ]

#             if len(numeric_lines) >= 2:
#                 reference_range = (
#                     numeric_lines[0]
#                     + " - "
#                     + numeric_lines[1]
#                 )

#     # --------------------------------------
#     # Save parameter
#     # --------------------------------------

#     results.append({
#         "parameter": parameter,
#         "value": value,
#         "unit": unit,
#         "reference_range": reference_range
#     })


# # ==========================================
# # STEP 6: SAVE JSON
# # ==========================================

# with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
#     json.dump(results, file, indent=4, ensure_ascii=False)


# # ==========================================
# # STEP 7: DISPLAY RESULTS
# # ==========================================

# print("\n===== MEDICAL PARAMETERS =====\n")

# for result in results:
#     print("Parameter:", result["parameter"])
#     print("Value:", result["value"])
#     print("Unit:", result["unit"])
#     print("Reference Range:", result["reference_range"])
#     print("-----------------------------")

# print("\nTotal parameters:", len(results))
# print("Saved to:", OUTPUT_FILE)








import json
import re
import os

# ==========================================
# STEP 1: FILE PATHS
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_FILE = os.path.join(BASE_DIR, "cleaned_text.txt")
OUTPUT_FILE = os.path.join(BASE_DIR, "extracted_parameters.json")


# ==========================================
# STEP 2: READ CLEANED TEXT
# ==========================================

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    lines = [
        line.strip()
        for line in file
        if line.strip()
    ]


# ==========================================
# STEP 3: PARAMETER CONFIGURATION
# ==========================================

parameters = [
    "Hemoglobin (Hb)",
    "Total WBC Count",
    "RBC Count",
    "Hematocrit (HCT)",
    "MCV",
    "Platelet Count",
    "Fasting Blood Sugar",
    "Urea",
    "Creatinine",
    "Uric Acid",
    "Total Cholesterol",
    "Triglycerides",
    "HDL Cholesterol",
    "LDL Cholesterol"
]

units = [
    "g/dL",
    "million/uL",
    "/uL",
    "mg/dL",
    "%"
]

# These limits are based on the current demo report.
# OCR has removed the '<' symbol from these ranges.

one_sided_ranges = {
    "Total Cholesterol": "<",
    "Triglycerides": "<",
    "LDL Cholesterol": "<"
}


# ==========================================
# STEP 4: HELPER FUNCTIONS
# ==========================================

def is_number(text):

    return bool(
        re.fullmatch(
            r"[0-9,]+(?:\.[0-9]+)?",
            text.strip()
        )
    )


def is_range(text):

    return bool(
        re.fullmatch(
            r"[<>]?\s*[0-9,.]+\s*-\s*[0-9,.]+",
            text.strip()
        )
    )


def normalize_unit(text):

    corrections = {
        "gldL": "g/dL",
        "luL": "/uL",
        "Zul": "/uL",
        "millionluL": "million/uL",
        "mgldL": "mg/dL"
    }

    return corrections.get(text.strip(), text.strip())


# ==========================================
# STEP 5: PARAMETER MATCHING
# ==========================================

def matches_parameter(line, parameter):

    line = line.casefold().strip()

    if parameter == "Fasting Blood Sugar":

        return line in [
            "fasting blood",
            "fasting blood sugar"
        ]

    return line == parameter.casefold()


# ==========================================
# STEP 6: FIND PARAMETER POSITIONS
# ==========================================

parameter_positions = {}

for parameter in parameters:

    for i, line in enumerate(lines):

        if matches_parameter(line, parameter):

            parameter_positions[parameter] = i
            break


# ==========================================
# STEP 7: EXTRACT EACH PARAMETER
# ==========================================

results = []

found_parameters = sorted(
    parameter_positions.items(),
    key=lambda item: item[1]
)

for parameter, start in found_parameters:

    # Find the next parameter position

    next_positions = [
        position
        for name, position in found_parameters
        if position > start
    ]

    end = min(next_positions) if next_positions else len(lines)

    block = lines[start + 1:end]

    value = ""
    unit = ""
    reference_range = ""

    # --------------------------------------
    # FIND RESULT VALUE
    # --------------------------------------

    for line in block:

        if is_number(line):

            value = line
            break

    # --------------------------------------
    # FIND UNIT
    # --------------------------------------

    for line in block:

        corrected = normalize_unit(line)

        if corrected in units:

            unit = corrected
            break

    # --------------------------------------
    # FIND REFERENCE RANGE
    # --------------------------------------

    if value:

        value_index = block.index(value)

        remaining = block[value_index + 1:]

        # Skip unit

        if remaining and normalize_unit(remaining[0]) in units:

            remaining = remaining[1:]

        # Case 1: Complete reference range

        for line in remaining:

            if is_range(line):

                reference_range = line
                break

        # Case 2: Split reference range

        if not reference_range:

            numeric_lines = [
                line for line in remaining
                if is_number(line)
            ]

            if len(numeric_lines) >= 2:

                reference_range = (
                    numeric_lines[0]
                    + " - "
                    + numeric_lines[1]
                )

            # Case 3: One-sided reference range

            elif len(numeric_lines) == 1:

                if parameter in one_sided_ranges:

                    operator = one_sided_ranges[parameter]

                    reference_range = (
                        operator + " " + numeric_lines[0]
                    )

    # --------------------------------------
    # SAVE RESULT
    # --------------------------------------

    results.append({

        "parameter": parameter,

        "value": value,

        "unit": unit,

        "reference_range": reference_range

    })


# ==========================================
# STEP 8: SAVE JSON
# ==========================================

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:

    json.dump(
        results,
        file,
        indent=4,
        ensure_ascii=False
    )


# ==========================================
# STEP 9: DISPLAY RESULTS
# ==========================================

print("\n===== MEDICAL PARAMETERS =====\n")

for result in results:

    print("Parameter:", result["parameter"])

    print("Value:", result["value"])

    print("Unit:", result["unit"])

    print("Reference Range:", result["reference_range"])

    print("-----------------------------")


print("\nTotal parameters:", len(results))

print("Saved to:", OUTPUT_FILE) 