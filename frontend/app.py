import json
import os
import re
import sys

import easyocr
import numpy as np
import streamlit as st
from PIL import Image
# from report_comparison import compare_reports   # recommendation 
from health_recommendations import generate_health_recommendations  #recommendation
from pdf_generator import generate_pdf_report   # pdf report 
from history import (
    HISTORY_DIR,
    save_report,
    get_report_history,
    delete_report,
)

from report_comparison import compare_reports
# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Medical Report AI",
    page_icon="🩺",
    layout="wide"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OCR_DIR = os.path.join(BASE_DIR, "ocr_service")

AI_SERVICE_DIR = os.path.join(
    os.path.dirname(BASE_DIR),
    "ai-service"
)

sys.path.insert(0, AI_SERVICE_DIR)

from rag.connect_memory_with_llm import (
    initialize_chatbot,
    ask_question
)

@st.cache_resource
def load_chatbot():
    return initialize_chatbot()

# ==========================================
# 2. LOAD OCR READER
# ==========================================

@st.cache_resource
def load_ocr_reader():
    return easyocr.Reader(["en"], gpu=False)


# ==========================================
# 3. HELPER FUNCTIONS
# ==========================================

def clean_extracted_text(text):

    corrections = {
        "gldL": "g/dL",
        "millionluL": "million/uL",
        "luL": "/uL",
        "l uL": "/uL",
        "Zul": "/uL",
    }

    cleaned_lines = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        for wrong, right in corrections.items():
            line = line.replace(wrong, right)

        line = re.sub(r"[ \t]+", " ", line)

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def is_number(text):

    return bool(
        re.fullmatch(r"[0-9,]+(?:\.[0-9]+)?", text.strip())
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
    }

    return corrections.get(text.strip(), text.strip())


# ==========================================
# 4. PARAMETER EXTRACTION
# ==========================================

# def extract_parameters(cleaned_text):

#     lines = [
#         line.strip()
#         for line in cleaned_text.splitlines()
#         if line.strip()
#     ]

#     parameters = [
#         "Hemoglobin (Hb)",
#         "Total WBC Count",
#         "RBC Count",
#         "Hematocrit (HCT)",
#         "MCV",
#         "Platelet Count",
#         "Fasting Blood Sugar",
#         "Urea",
#         "Creatinine",
#         "Uric Acid",
#         "Total Cholesterol",
#         "Triglycerides",
#         "HDL Cholesterol",
#         "LDL Cholesterol",
#     ]

#     units = ["g/dL", "million/uL", "/uL", "mg/dL", "%", "fL"]

#     extracted = []

#     for parameter in parameters:

#         try:
#             start = lines.index(parameter)

#         except ValueError:

#             extracted.append({
#                 "parameter": parameter,
#                 "value": "",
#                 "unit": "",
#                 "reference_range": "",
#                 "status": "UNKNOWN",
#             })

#             continue

#         next_positions = [
#             i for i, line in enumerate(lines)
#             if i > start and line in parameters
#         ]

#         end = min(next_positions) if next_positions else len(lines)

#         block = lines[start + 1:end]

#         value = ""
#         value_index = -1

#         for i, line in enumerate(block):

#             if is_number(line):
#                 value = line
#                 value_index = i
#                 break

#         unit = ""

#         for line in block:

#             candidate = normalize_unit(line)

#             if candidate in units:
#                 unit = candidate
#                 break

#         reference_range = ""

#         if value_index >= 0:

#             remaining = block[value_index + 1:]

#             if remaining and normalize_unit(remaining[0]) in units:
#                 remaining = remaining[1:]

#             for line in remaining:

#                 if is_range(line):
#                     reference_range = line
#                     break

#             # Handle ranges split into two numeric lines by OCR.
#             if not reference_range:

#                 numeric_lines = [
#                     line for line in remaining
#                     if is_number(line)
#                 ]

#                 if len(numeric_lines) >= 2:

#                     reference_range = (
#                         f"{numeric_lines[0]} - {numeric_lines[1]}"
#                     )

#                 # Handle one-sided ranges such as < 200 or > 40.
#                 elif len(numeric_lines) == 1:

#                     previous_symbols = [
#                         line for line in remaining
#                         if line in ["<", ">"]
#                     ]

#                     if previous_symbols:
#                         reference_range = (
#                             previous_symbols[0] + " " + numeric_lines[0]
#                         )

#         extracted.append({
#             "parameter": parameter,
#             "value": value,
#             "unit": unit,
#             "reference_range": reference_range,
#             "status": "UNKNOWN",
#         })

#     return extracted









# ==========================================
# 4. PARAMETER EXTRACTION
# ==========================================

def extract_parameters(cleaned_text):

    lines = [
        line.strip()
        for line in cleaned_text.splitlines()
        if line.strip()
    ]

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
        "LDL Cholesterol",
    ]

    units = [
        "g/dL",
        "million/uL",
        "/uL",
        "mg/dL",
        "%",
        "fL"
    ]

    # OCR may split Fasting Blood Sugar into two lines.
    aliases = {
        "Fasting Blood Sugar": [
            "Fasting Blood Sugar",
            "Fasting Blood"
        ]
    }

    # Current demo report uses one-sided upper limits.
    one_sided_ranges = {
        "Total Cholesterol": "<",
        "Triglycerides": "<",
        "LDL Cholesterol": "<"
    }

    # --------------------------------------
    # FIND PARAMETER POSITIONS
    # --------------------------------------

    parameter_positions = {}

    for parameter in parameters:

        possible_names = aliases.get(
            parameter,
            [parameter]
        )

        for i, line in enumerate(lines):

            if line.casefold() in [
                name.casefold()
                for name in possible_names
            ]:

                parameter_positions[parameter] = i
                break

    # --------------------------------------
    # SORT PARAMETERS BY POSITION
    # --------------------------------------

    found_parameters = sorted(
        parameter_positions.items(),
        key=lambda item: item[1]
    )

    extracted = []

    # --------------------------------------
    # EXTRACT EACH PARAMETER
    # --------------------------------------

    for parameter, start in found_parameters:

        next_positions = [
            position
            for name, position in found_parameters
            if position > start
        ]

        end = (
            min(next_positions)
            if next_positions
            else len(lines)
        )

        block = lines[start + 1:end]

        value = ""
        unit = ""
        reference_range = ""

        # ----------------------------------
        # FIND VALUE
        # ----------------------------------

        value_index = -1

        for i, line in enumerate(block):

            if is_number(line):

                value = line
                value_index = i
                break

        # ----------------------------------
        # FIND UNIT
        # ----------------------------------

        for line in block:

            candidate = normalize_unit(line)

            if candidate in units:

                unit = candidate
                break

        # ----------------------------------
        # FIND REFERENCE RANGE
        # ----------------------------------

        if value_index >= 0:

            remaining = block[value_index + 1:]

            # Skip unit after value.

            if remaining:

                if normalize_unit(remaining[0]) in units:

                    remaining = remaining[1:]

            # Case 1: Complete range

            for line in remaining:

                if is_range(line):

                    reference_range = line
                    break

            # Case 2: Split range

            if not reference_range:

                numeric_lines = [
                    line
                    for line in remaining
                    if is_number(line)
                ]

                if len(numeric_lines) >= 2:

                    reference_range = (
                        numeric_lines[0]
                        + " - "
                        + numeric_lines[1]
                    )

                # Case 3: One-sided range
                # Example: <200, <150, <130

                elif len(numeric_lines) == 1:

                    if parameter in one_sided_ranges:

                        operator = one_sided_ranges[parameter]

                        reference_range = (
                            operator + " " + numeric_lines[0]
                        )

        # ----------------------------------
        # SAVE EXTRACTED PARAMETER
        # ----------------------------------

        extracted.append({

            "parameter": parameter,

            "value": value,

            "unit": unit,

            "reference_range": reference_range,

            "status": "UNKNOWN"

        })

    # --------------------------------------
    # ADD MISSING PARAMETERS
    # --------------------------------------

    extracted_names = [
        item["parameter"]
        for item in extracted
    ]

    for parameter in parameters:

        if parameter not in extracted_names:

            extracted.append({

                "parameter": parameter,

                "value": "",

                "unit": "",

                "reference_range": "",

                "status": "UNKNOWN"

            })

    # Maintain original parameter order.

    extracted.sort(
        key=lambda item: parameters.index(item["parameter"])
    )

    return extracted





# ==========================================
# 5. PARAMETER ANALYSIS
# ==========================================

def to_number(value):

    try:
        return float(str(value).replace(",", "").strip())

    except (ValueError, TypeError):
        return None


def analyze_result(value, reference_range):

    if not value or not reference_range:
        return "UNKNOWN"

    numeric_value = to_number(value)

    if numeric_value is None:
        return "UNKNOWN"

    reference_range = str(reference_range).strip()

    match = re.fullmatch(
        r"([0-9,.]+)\s*-\s*([0-9,.]+)",
        reference_range
    )

    if match:

        lower = to_number(match.group(1))
        upper = to_number(match.group(2))

        if lower is None or upper is None or lower > upper:
            return "UNKNOWN"

        if numeric_value < lower:
            return "LOW"

        if numeric_value > upper:
            return "HIGH"

        return "NORMAL"

    match = re.fullmatch(
        r"([<>])\s*([0-9,.]+)",
        reference_range
    )

    if match:

        operator = match.group(1)
        limit = to_number(match.group(2))

        if limit is None:
            return "UNKNOWN"

        if operator == "<":
            return "NORMAL" if numeric_value < limit else "HIGH"

        return "NORMAL" if numeric_value > limit else "LOW"

    return "UNKNOWN"


def analyze_parameters(parameters):

    for item in parameters:

        item["status"] = analyze_result(
            item.get("value", ""),
            item.get("reference_range", "")
        )

    return parameters


# ==========================================
# 6. HEALTH SUMMARY
# ==========================================

def make_health_summary(parameters):

    low = [
        p["parameter"]
        for p in parameters
        if p["status"] == "LOW"
    ]

    high = [
        p["parameter"]
        for p in parameters
        if p["status"] == "HIGH"
    ]

    normal = [
        p["parameter"]
        for p in parameters
        if p["status"] == "NORMAL"
    ]

    unknown = [
        p["parameter"]
        for p in parameters
        if p["status"] == "UNKNOWN"
    ]

    if low or high:

        overall = (
            "Some extracted values fall outside the reference ranges "
            "captured from the report. Please review them with a qualified clinician."
        )

    elif unknown:

        overall = (
            "Some parameters could not be assessed because a value or reference "
            "range was missing or unclear in the extracted text."
        )

    else:

        overall = (
            "All assessed values are within their extracted reference ranges. "
            "This is not a medical diagnosis."
        )

    return {
        "total_parameters": len(parameters),
        "low_parameters": low,
        "high_parameters": high,
        "normal_parameters": normal,
        "unknown_parameters": unknown,
        "overall_summary": overall,
    }


# ==========================================
# 7. SAVE JSON FILES
# ==========================================

def save_json(data, filename):

    os.makedirs(OCR_DIR, exist_ok=True)

    path = os.path.join(OCR_DIR, filename)

    with open(path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    return path


# ==========================================
# 8. APPLICATION TITLE
# ==========================================

st.title("🩺 Medical Report AI")

st.write(
    "Upload a medical report image to extract text, identify supported "
    "parameters, and compare available values with the ranges captured from the report."
)

st.info(
    "Academic project prototype only. OCR may misread values, units, or reference "
    "ranges. Verify results against the original report; this tool does not provide a diagnosis."
)

st.divider()


# ==========================================
# 9. UPLOAD MEDICAL REPORT
# ==========================================

st.header("📄 Upload Medical Report")

uploaded_file = st.file_uploader(
    "Choose a medical report image",
    type=["png", "jpg", "jpeg"]
)


# ==========================================
# 10. DISPLAY REPORT AND PROCESS
# ==========================================

if uploaded_file is not None:

    st.success("Report uploaded successfully!")

    st.write("**File name:**", uploaded_file.name)
    st.write("**File type:**", uploaded_file.type)

    try:

        image = Image.open(uploaded_file).convert("RGB")

    except Exception:

        st.error("The uploaded file could not be opened as an image.")
        st.stop()

    st.subheader("📷 Uploaded Report")

    st.image(
        image,
        caption="Medical Report",
        use_container_width=True
    )

    if st.button("Analyze Medical Report", type="primary"):

        try:

            with st.spinner("Running OCR and analyzing the report..."):

                reader = load_ocr_reader()

                image_array = np.array(image)

                ocr_results = reader.readtext(image_array)

                extracted_text = "\n".join(
                    result[1] for result in ocr_results
                )

                cleaned_text = clean_extracted_text(extracted_text)

                parameters = extract_parameters(cleaned_text)

                parameters = analyze_parameters(parameters)

                summary = make_health_summary(parameters)

                # Save report and analysis in Report History.
                history_data = {
                    "extracted_text": extracted_text,
                    "cleaned_text": cleaned_text,
                    "parameters": parameters,
                    "summary": summary,
                }

                report_id = save_report(
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    history_data
                )

                # Save current pipeline output files.
                save_json(
                    parameters,
                    "extracted_parameters.json"
                )

                save_json(
                    parameters,
                    "analyzed_parameters.json"
                )

                save_json(
                    summary,
                    "health_summary.json"
                )

                with open(
                    os.path.join(OCR_DIR, "extracted_text.txt"),
                    "w",
                    encoding="utf-8"
                ) as file:

                    file.write(extracted_text)

                with open(
                    os.path.join(OCR_DIR, "cleaned_text.txt"),
                    "w",
                    encoding="utf-8"
                ) as file:

                    file.write(cleaned_text)

            st.session_state["medical_report_result"] = {
                "extracted_text": extracted_text,
                "cleaned_text": cleaned_text,
                "parameters": parameters,
                "summary": summary,
                "report_id": report_id,
            }

            st.success(
                "Report analysis completed and saved to Report History!"
            )

        except Exception as error:

            st.error("Report analysis failed.")
            st.code(str(error))


# ==========================================
# 11. SHOW ANALYSIS RESULTS
# ==========================================

report_result = st.session_state.get("medical_report_result")

if report_result:

    st.divider()

    st.header("📊 Analysis Dashboard")

    summary = report_result["summary"]

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Total Parameters",
        summary["total_parameters"]
    )

    col2.metric(
        "Low",
        len(summary["low_parameters"])
    )

    col3.metric(
        "High",
        len(summary["high_parameters"])
    )

    col4.metric(
        "Normal",
        len(summary["normal_parameters"])
    )

    col5.metric(
        "Unknown",
        len(summary["unknown_parameters"])
    )

    st.caption(
        "Saved report ID: " +
        report_result.get("report_id", "Not available")
    )

    st.subheader("🧪 Extracted Parameter Results")

    st.caption(
        "Statuses are based only on the reference ranges extracted from the uploaded report. "
        "Unknown means there was not enough clear information to compare."
    )

    display_rows = []

    for item in report_result["parameters"]:

        display_rows.append({
            "Parameter": item["parameter"],
            "Value": item["value"] or "Not detected",
            "Unit": item["unit"] or "Not detected",
            "Reference Range": item["reference_range"] or "Not detected",
            "Status": item["status"],
        })

    st.dataframe(
        display_rows,
        use_container_width=True,
        hide_index=True
    )

    # recommendation 
    # ==========================================
    # SMART HEALTH INSIGHTS
    # ==========================================

    st.divider()

    st.subheader("💡 Smart Health Insights")

    st.write(
        "Personalized educational suggestions based on "
        "the extracted medical report parameters."
    )

    health_insights = generate_health_recommendations(
        report_result["parameters"]
    )

    for insight in health_insights:

        with st.expander(
            f"{insight['parameter']} | {insight['status']}"
        ):

            st.write(insight["message"])

            st.markdown("**Suggestions:**")

            for suggestion in insight["suggestions"]:

                st.markdown(f"- {suggestion}")

    st.caption(
        "These insights are for educational purposes only. "
        "They are not a medical diagnosis or treatment advice. "
        "Please consult a qualified healthcare professional."
    )           
    # recommendation upto here 



    st.subheader("📝 Overall Summary")

    st.write(summary["overall_summary"])

    if summary["low_parameters"]:

        st.warning(
            "LOW: " + ", ".join(summary["low_parameters"])
        )

    if summary["high_parameters"]:

        st.warning(
            "HIGH: " + ", ".join(summary["high_parameters"])
        )

    if summary["unknown_parameters"]:

        st.info(
            "UNKNOWN: " + ", ".join(summary["unknown_parameters"]) +
            ". Please verify their values and reference ranges on the original report."
        )

    with st.expander("View extracted OCR text"):

        st.text_area(
            "Extracted text",
            value=report_result["extracted_text"],
            height=250,
            key="extracted_text_view"
        )

    with st.expander("View cleaned text"):

        st.text_area(
            "Cleaned text",
            value=report_result["cleaned_text"],
            height=250,
            key="cleaned_text_view"
        )

    json_bytes = json.dumps(
        {
            "parameters": report_result["parameters"],
            "summary": report_result["summary"],
        },
        indent=4,
        ensure_ascii=False
    ).encode("utf-8")

    st.download_button(
        "Download Analysis (JSON)",
        data=json_bytes,
        file_name="medical_report_analysis.json",
        mime="application/json"
    )

    # ==========================================
    # PDF REPORT DOWNLOAD
    # ==========================================

    pdf_file = generate_pdf_report(
        parameters=report_result["parameters"],
        health_insights=health_insights,
        health_summary=report_result["summary"]
    )

    st.download_button(
        label="📄 Download Medical Report (PDF)",
        data=pdf_file.getvalue(),
        file_name="Medical_Report_Analysis.pdf",
        mime="application/pdf",
        key="download_pdf_report"
    )
    # ==========================================
    # AI MEDICAL REPORT CHATBOT
    # ==========================================

    st.divider()
    st.subheader("🤖 AI Medical Report Assistant")

    st.write(
        "Ask questions about your uploaded medical report."
    )

    # Map frontend parameter names to chatbot parameter names
    parameter_mapping = {
        "Hemoglobin (Hb)": "Hemoglobin",
        "Total WBC Count": "WBC",
        "Platelet Count": "Platelets",
        "Fasting Blood Sugar": "Glucose",
        "Creatinine": "Creatinine",
        "Total Cholesterol": "Total_Cholesterol",
        "HDL Cholesterol": "HDL",
        "LDL Cholesterol": "LDL",

        "RBC Count": "RBC",
        "Hematocrit (HCT)": "HCT",
        "MCV": "MCV",
        "Urea": "Urea",
        "Uric Acid": "Uric_Acid",
        "Triglycerides": "Triglycerides"
    }

    chatbot_parameters = {}

    for item in report_result["parameters"]:

        original_name = item.get("parameter", "")
        chatbot_name = parameter_mapping.get(original_name)

        if chatbot_name:
            chatbot_parameters[chatbot_name] = {
                "value": item.get("value"),
                "unit": item.get("unit"),
                "reference_range": item.get("reference_range"),
                "status": item.get("status")
            }

    analysis_results = {
        "parameters": chatbot_parameters
    }

    # Chat history
    if "medical_chat_history" not in st.session_state:
        st.session_state["medical_chat_history"] = []

    for message in st.session_state["medical_chat_history"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask anything about your medical report..."
    )

    if question:

        st.session_state["medical_chat_history"].append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        try:
            with st.spinner("AI is analyzing your question..."):

                llm, db = load_chatbot()

                response = ask_question(
                    question=question,
                    llm=llm,
                    db=db,
                    report_data=report_result,
                    analysis_results=analysis_results
                )

                answer = response.get("answer", "No answer generated.")

            st.session_state["medical_chat_history"].append({
                "role": "assistant",
                "content": answer
            })

            with st.chat_message("assistant"):
                st.markdown(answer)

        except Exception as error:
            st.error("Chatbot could not process your question.")
            st.code(str(error))


# ==========================================
# 12. REPORT HISTORY
# ==========================================

st.divider()

st.header("📁 Report History")

st.write(
    "Previously analyzed reports saved on this computer."
)

history_reports = get_report_history()

if not history_reports:

    st.info(
        "No saved reports yet. Analyze a medical report to see it here."
    )

else:

    for saved_report in history_reports:

        report_id = saved_report.get("report_id", "")

        report_name = saved_report.get(
            "report_name",
            "Unnamed report"
        )

        upload_date = saved_report.get(
            "upload_date",
            "Date unavailable"
        )

        analysis = saved_report.get("analysis", {})

        saved_summary = analysis.get("summary", {})

        low_count = len(
            saved_summary.get("low_parameters", [])
        )

        high_count = len(
            saved_summary.get("high_parameters", [])
        )

        normal_count = len(
            saved_summary.get("normal_parameters", [])
        )

        with st.expander(
            f"{report_name} | {upload_date} | "
            f"LOW: {low_count} | HIGH: {high_count} | NORMAL: {normal_count}"
        ):

            st.write("**Report ID:**", report_id)

            # Display saved original report image.
            if report_id:

                report_folder = os.path.join(
                    HISTORY_DIR,
                    report_id
                )

                image_files = [
                    name for name in os.listdir(report_folder)
                    if name.startswith("original_report.")
                ] if os.path.isdir(report_folder) else []

                if image_files:

                    st.image(
                        os.path.join(
                            report_folder,
                            image_files[0]
                        ),
                        caption=report_name,
                        use_container_width=True
                    )

            if saved_summary:

                st.write(
                    "**Overall Summary:**",
                    saved_summary.get(
                        "overall_summary",
                        "Not available"
                    )
                )

            saved_parameters = analysis.get(
                "parameters",
                []
            )

            if saved_parameters:

                saved_rows = []

                for item in saved_parameters:

                    saved_rows.append({
                        "Parameter": item.get("parameter", ""),
                        "Value": item.get("value", "") or "Not detected",
                        "Unit": item.get("unit", "") or "Not detected",
                        "Reference Range": item.get("reference_range", "") or "Not detected",
                        "Status": item.get("status", "UNKNOWN"),
                    })

                st.dataframe(
                    saved_rows,
                    use_container_width=True,
                    hide_index=True
                )

            if analysis.get("extracted_text"):

                st.text_area(
                    "Saved OCR text",
                    value=analysis["extracted_text"],
                    height=180,
                    key=f"history_ocr_{report_id}"
                )

            if st.button(
                "Delete this report",
                key=f"delete_{report_id}"
            ):

                if delete_report(report_id):

                    st.success("Report deleted from history.")

                    st.rerun()

                else:

                    st.error("Could not delete this report.")



# ==========================================
# 13. REPORT COMPARISON
# ==========================================

st.divider()

st.header("📊 Report Comparison")

st.write(
    "Select two previously saved medical reports "
    "to compare their extracted parameters."
)

if len(history_reports) < 2:

    st.info(
        "At least two saved reports are required for comparison."
    )

else:

    report_options = list(range(len(history_reports)))

    def report_label(index):

        report = history_reports[index]

        return (
            f"{report.get('report_name', 'Unnamed Report')} | "
            f"{report.get('upload_date', 'Date unavailable')}"
        )

    col1, col2 = st.columns(2)

    with col1:

        old_index = st.selectbox(
            "Select Older Report",
            options=report_options,
            index=1,
            format_func=report_label,
            key="old_report_selection"
        )

    with col2:

        new_index = st.selectbox(
            "Select Newer Report",
            options=report_options,
            index=0,
            format_func=report_label,
            key="new_report_selection"
        )

    if st.button("Compare Reports", type="primary"):

        if old_index == new_index:

            st.warning(
                "Please select two different reports."
            )

        else:

            old_report = history_reports[old_index]

            new_report = history_reports[new_index]

            comparison_results = compare_reports(
                old_report,
                new_report
            )

            if comparison_results:

                st.subheader("Comparison Results")

                st.dataframe(
                    comparison_results,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.warning(
                    "No common parameters were found "
                    "between the selected reports."
                )



# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.caption("Medical Report AI | Academic Project")



















