# ==========================================
# SMART HEALTH INSIGHTS
# ==========================================

def generate_health_recommendations(parameters):

    recommendations = []

    health_guidance = {
        "Hemoglobin (Hb)": {
            "LOW": (
                "Hemoglobin is below the reference range.",
                [
                    "Include iron-containing foods such as beans, lentils and green leafy vegetables.",
                    "Vitamin C-containing foods can help the body absorb iron.",
                    "Consult a healthcare professional to understand the possible cause."
                ]
            ),
            "HIGH": (
                "Hemoglobin is above the reference range.",
                [
                    "Discuss this result with a healthcare professional.",
                    "Maintain adequate hydration unless your doctor has advised otherwise."
                ]
            )
        },

        "Platelet Count": {
            "LOW": (
                "Platelet count is below the reference range.",
                [
                    "Discuss this result with a healthcare professional.",
                    "Seek prompt medical care if you experience unusual bleeding or bruising."
                ]
            ),
            "HIGH": (
                "Platelet count is above the reference range.",
                [
                    "Consult a healthcare professional for further evaluation.",
                    "Do not start medicines or supplements without medical advice."
                ]
            )
        },

        "Total Cholesterol": {
            "HIGH": (
                "Total cholesterol is above the extracted reference range.",
                [
                    "Choose a balanced diet with vegetables, fruits and whole grains.",
                    "Regular physical activity can support heart health.",
                    "Discuss your cholesterol results with a healthcare professional."
                ]
            )
        },

        "LDL Cholesterol": {
            "HIGH": (
                "LDL cholesterol is above the extracted reference range.",
                [
                    "Choose foods lower in saturated and trans fats.",
                    "Include fibre-rich foods such as fruits, vegetables and oats.",
                    "Discuss your result with a healthcare professional."
                ]
            )
        },

        "Total WBC Count": {
            "LOW": (
                "White blood cell count is below the reference range.",
                [
                    "Discuss this result with a healthcare professional.",
                    "The result should be interpreted along with symptoms and medical history."
                ]
            ),
            "HIGH": (
                "White blood cell count is above the reference range.",
                [
                    "Consult a healthcare professional for interpretation.",
                    "An abnormal WBC count can have different causes and does not confirm an infection by itself."
                ]
            )
        }
    }

    for item in parameters:

        parameter = item.get("parameter", "Unknown Parameter")
        value = item.get("value", "Not Detected")
        status = str(item.get("status", "UNKNOWN")).upper()

        if status == "UNKNOWN":

            message = "This parameter could not be confidently assessed."

            suggestions = [
                "Check the original medical report.",
                "Verify the extracted value and reference range."
            ]

        elif status == "NORMAL":

            message = "This value is within the extracted reference range."

            suggestions = [
                "Continue maintaining a balanced lifestyle.",
                "Follow your healthcare professional's routine advice."
            ]

        elif parameter in health_guidance and status in health_guidance[parameter]:

            message, suggestions = health_guidance[parameter][status]

        else:

            message = f"This value is {status.lower()} compared with the extracted reference range."

            suggestions = [
                "Discuss this result with a healthcare professional.",
                "Interpret this value along with other test results and medical history."
            ]

        recommendations.append({
            "parameter": parameter,
            "value": value,
            "status": status,
            "message": message,
            "suggestions": suggestions
        })

    return recommendations