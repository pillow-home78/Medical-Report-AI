
import json


# ==========================================
# STEP 1: Read analyzed parameters
# ==========================================

with open(
    "ocr_service/analyzed_parameters.json",
    "r",
    encoding="utf-8"
) as file:

    results = json.load(file)


# ==========================================
# STEP 2: Create lists for each status
# ==========================================

low_parameters = []
high_parameters = []
normal_parameters = []
unknown_parameters = []


# ==========================================
# STEP 3: Categorize parameters
# ==========================================

for result in results:

    parameter = result["parameter"]
    status = result["status"]

    if status == "LOW":
        low_parameters.append(parameter)

    elif status == "HIGH":
        high_parameters.append(parameter)

    elif status == "NORMAL":
        normal_parameters.append(parameter)

    elif status == "UNKNOWN":
        unknown_parameters.append(parameter)


# ==========================================
# STEP 4: Create summary
# ==========================================

summary = {
    "total_parameters": len(results),

    "low_count": len(low_parameters),
    "low_parameters": low_parameters,

    "high_count": len(high_parameters),
    "high_parameters": high_parameters,

    "normal_count": len(normal_parameters),
    "normal_parameters": normal_parameters,

    "unknown_count": len(unknown_parameters),
    "unknown_parameters": unknown_parameters
}


# ==========================================
# STEP 5: Display Health Summary
# ==========================================

print("\n===== HEALTH SUMMARY =====\n")

print("Total Parameters:", summary["total_parameters"])


print("\nLow Parameters:")

if low_parameters:
    for parameter in low_parameters:
        print("-", parameter)
else:
    print("- None")


print("\nHigh Parameters:")

if high_parameters:
    for parameter in high_parameters:
        print("-", parameter)
else:
    print("- None")


print("\nNormal Parameters:")

if normal_parameters:
    for parameter in normal_parameters:
        print("-", parameter)
else:
    print("- None")


print("\nUnknown Parameters:")

if unknown_parameters:
    for parameter in unknown_parameters:
        print("-", parameter)
else:
    print("- None")


# ==========================================
# STEP 6: Overall Summary
# ==========================================

print("\n===== OVERALL SUMMARY =====\n")

if low_parameters or high_parameters:

    overall_message = (
        "Some parameters are outside the provided "
        "reference ranges."
    )

else:

    overall_message = (
        "All parameters with available reference ranges "
        "are within the provided ranges."
    )

print(overall_message)

print(
    "\nNote: This summary compares values with the "
    "reference ranges provided in the report."
)


# ==========================================
# STEP 7: Add overall message to summary
# ==========================================

summary["overall_summary"] = overall_message

summary["note"] = (
    "This summary compares values with the "
    "reference ranges provided in the report."
)


# ==========================================
# STEP 8: Save summary to JSON
# ==========================================

with open(
    "ocr_service/health_summary.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        summary,
        file,
        indent=4
    )


print("\nHealth summary saved successfully!")
print("File: ocr_service/health_summary.json")

