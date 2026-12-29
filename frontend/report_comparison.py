# ==========================================
# REPORT COMPARISON FUNCTIONS
# ==========================================


def convert_to_number(value):
    """
    Convert report values into numbers.
    Example: '2,50,000' becomes 250000.
    """

    try:
        return float(str(value).replace(",", "").strip())

    except (ValueError, TypeError):
        return None


def compare_reports(old_report, new_report):
    """
    Compare parameters from two saved medical reports.
    """

    old_analysis = old_report.get("analysis", {})
    new_analysis = new_report.get("analysis", {})

    old_parameters = old_analysis.get("parameters", [])
    new_parameters = new_analysis.get("parameters", [])

    # Create dictionaries using parameter names
    old_data = {
        item.get("parameter"): item
        for item in old_parameters
    }

    new_data = {
        item.get("parameter"): item
        for item in new_parameters
    }

    # Get common parameter names
    common_parameters = sorted(
        set(old_data.keys()) & set(new_data.keys())
    )

    comparison_results = []

    for parameter in common_parameters:

        old_item = old_data[parameter]
        new_item = new_data[parameter]

        old_value = old_item.get("value", "")
        new_value = new_item.get("value", "")

        old_number = convert_to_number(old_value)
        new_number = convert_to_number(new_value)

        # Calculate numerical difference
        if old_number is not None and new_number is not None:

            difference = round(new_number - old_number, 2)

            if difference > 0:
                change = "Increased"

            elif difference < 0:
                change = "Decreased"

            else:
                change = "No Change"

        else:
            difference = "Not Available"
            change = "Cannot Compare"

        comparison_results.append({

            "Parameter": parameter,

            "Old Value": old_value or "Not Detected",

            "New Value": new_value or "Not Detected",

            "Difference": difference,

            "Change": change,

            "Old Status": old_item.get("status", "UNKNOWN"),

            "New Status": new_item.get("status", "UNKNOWN")

        })

    return comparison_results