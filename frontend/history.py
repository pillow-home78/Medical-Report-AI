import os
import json
import uuid
from datetime import datetime


# Main project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Folder where all reports will be stored
HISTORY_DIR = os.path.join(BASE_DIR, "report_history")


# Create history folder if it does not exist
os.makedirs(HISTORY_DIR, exist_ok=True)


# Function to save an analyzed report
def save_report(report_name, report_bytes, analysis_data):

    # Generate a unique ID for every report
    report_id = str(uuid.uuid4())

    # Create a separate folder for this report
    report_folder = os.path.join(HISTORY_DIR, report_id)

    os.makedirs(report_folder, exist_ok=True)

    # Save uploaded report image
    file_extension = os.path.splitext(report_name)[1]

    if not file_extension:
        file_extension = ".png"

    image_path = os.path.join(
        report_folder,
        "original_report" + file_extension
    )

    with open(image_path, "wb") as file:
        file.write(report_bytes)

    # Prepare report information
    report_details = {
        "report_id": report_id,
        "report_name": report_name,
        "upload_date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "analysis": analysis_data
    }

    # Save analysis in JSON format
    json_path = os.path.join(report_folder, "analysis.json")

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(report_details, file, indent=4, ensure_ascii=False)

    return report_id


# Function to get all saved reports
def get_report_history():

    reports = []

    if not os.path.exists(HISTORY_DIR):
        return reports

    for report_id in os.listdir(HISTORY_DIR):

        report_folder = os.path.join(HISTORY_DIR, report_id)

        json_path = os.path.join(report_folder, "analysis.json")

        if os.path.isfile(json_path):

            try:
                with open(json_path, "r", encoding="utf-8") as file:
                    report_data = json.load(file)

                reports.append(report_data)

            except (json.JSONDecodeError, OSError):
                continue

    # Show newest reports first
    reports.sort(
        key=lambda x: x.get("upload_date", ""),
        reverse=True
    )

    return reports


# Function to get details of one report
def get_report_details(report_id):

    json_path = os.path.join(
        HISTORY_DIR,
        report_id,
        "analysis.json"
    )

    if not os.path.isfile(json_path):
        return None

    with open(json_path, "r", encoding="utf-8") as file:
        return json.load(file)


# Function to delete a saved report
def delete_report(report_id):

    import shutil

    report_folder = os.path.join(HISTORY_DIR, report_id)

    if os.path.isdir(report_folder):
        shutil.rmtree(report_folder)
        return True

    return False