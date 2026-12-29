# ============================================================
# MEDICAL REPORT AI
# FINAL ML + RAG + LOCAL OLLAMA INTEGRATION TEST
# ============================================================

from ml.integration import analyze_report
from rag.connect_memory_with_llm import (
    initialize_chatbot,
    ask_question,
)


# Example values only.
# Replace these with actual OCR-extracted report values.
# Do not assume missing units, reference ranges or test conditions.

sample_report = {
    "Hemoglobin": {"value": 10.2, "unit": "g/dL"},
    "WBC": {"value": 7500, "unit": "cells/mcL"},
    "Platelets": {"value": 250000, "unit": "platelets/mcL"},
    "Glucose": {"value": 160, "unit": "mg/dL"},
    "HbA1c": {"value": 6.8, "unit": "%"},
    "HDL": {"value": 38, "unit": "mg/dL"},
    "Total_Cholesterol": {"value": 220, "unit": "mg/dL"},
    "LDL": {"value": 145, "unit": "mg/dL"},
    "Creatinine": {"value": 1.0, "unit": "mg/dL"},
    "Albumin": {"value": 4.2, "unit": "g/dL"},
    "ALT": {"value": 30, "unit": "U/L"},
    "AST": {"value": 28, "unit": "U/L"},
    "Bilirubin": {"value": 0.8, "unit": "mg/dL"},
    "Calcium": {"value": 9.4, "unit": "mg/dL"},

    # Add only when actually available in the patient report:
    #
    # "_patient_info": {
    #     "age": 25,
    #     "sex": "Female",
    # },
    #
    # "_reference_ranges": {
    #     "Hemoglobin": {
    #         "low": 12.0,
    #         "high": 16.0,
    #     },
    # },
    #
    # "_test_conditions": {
    #     "Glucose": "fasting",
    # },
}


def get_report_analysis():
    print("\n====================================")
    print("       PATIENT REPORT ANALYSIS")
    print("====================================")

    results = analyze_report(sample_report)

    print("\nPATIENT INFORMATION:")
    print(results.get("patient_info", {}))

    print("\nREPORT PARAMETERS:")

    for parameter, details in results.get(
        "parameters", {}
    ).items():

        print(f"\nParameter: {parameter}")
        print("Value:", details.get("value"))
        print("Unit:", details.get("unit"))
        print("Status:", details.get("status"))
        print("Reference Range:", details.get("reference_range"))
        print("Range Source:", details.get("range_source"))

    print("\n====================================")
    print("             ML OUTPUT")
    print("====================================")

    ml_results = results.get("ml_prediction", {})

    print("Prediction:", ml_results.get("prediction"))
    print("Status:", ml_results.get("status"))
    print("Confidence:", ml_results.get("confidence"))
    print("Note:", ml_results.get("note"))

    print(
        "\nReminder: ML output is experimental. "
        "It is not a clinical diagnosis or validated "
        "diagnostic confidence."
    )

    return results


def start_report_chat(report_analysis):
    print("\nInitializing local Ollama chatbot...")

    llm, db = initialize_chatbot()

    print("\nSUCCESS! Report-aware chatbot is ready.")

    print("\nTry asking:")
    print("- explain my report")
    print("- explain my glucose result")
    print("- is my hemoglobin low?")
    print("- what does HbA1c measure?")
    print("- explain my cholesterol results")
    print("- what is creatinine?")

    print("\nType 'exit' to close the chatbot.")

    while True:
        question = input(
            "\nAsk a question about the report: "
        ).strip()

        if question.lower() in {"exit", "quit", "stop"}:
            print("\nChatbot closed.")
            break

        if not question:
            continue

        try:
            print("\nProcessing your question...")

            result = ask_question(
                question=question,
                llm=llm,
                db=db,
                report_data=sample_report,
                analysis_results=report_analysis,
            )

            print("\n====================================")
            print("                ANSWER")
            print("====================================\n")

            print(
                result.get(
                    "answer",
                    "No answer was generated.",
                )
            )

            print("\n====================================")
            print("           SOURCE DOCUMENTS")
            print("====================================\n")

            sources = result.get("sources", [])

            if sources:
                for source in sources:
                    print("-", source)
            else:
                print("No source documents found.")

        except Exception as error:
            print("\nQuestion failed:")
            print(error)


def main():
    print("\n====================================")
    print("          MEDICAL REPORT AI")
    print("====================================")

    try:
        report_analysis = get_report_analysis()
        start_report_chat(report_analysis)

    except Exception as error:
        print("\nApplication failed:")
        print(error)


if __name__ == "__main__":
    main()