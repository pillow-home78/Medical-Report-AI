import os
import pandas as pd


INPUT_FILE = os.path.join(
    "ml",
    "data",
    "processed",
    "medical_dataset.csv"
)

OUTPUT_FILE = os.path.join(
    "ml",
    "data",
    "processed",
    "training_dataset.csv"
)


def check_range(value, low, high):
    if pd.isna(value):
        return 0

    if value < low or value > high:
        return 1

    return 0


def create_targets(data):

    abnormal_counts = []

    for _, row in data.iterrows():

        count = 0

        # Hemoglobin
        # General adult demonstration range
        if not pd.isna(row["Hemoglobin"]):
            if row["Hemoglobin"] < 12 or row["Hemoglobin"] > 18:
                count += 1

        # WBC
        if not pd.isna(row["WBC"]):
            if row["WBC"] < 3.9 or row["WBC"] > 11.8:
                count += 1

        # Platelets
        if not pd.isna(row["Platelets"]):
            if row["Platelets"] < 150 or row["Platelets"] > 450:
                count += 1

        # Glucose
        if not pd.isna(row["Glucose"]):
            if row["Glucose"] < 70 or row["Glucose"] > 140:
                count += 1

        # HbA1c
        if not pd.isna(row["HbA1c"]):
            if row["HbA1c"] >= 6.5:
                count += 1

        # HDL
        if not pd.isna(row["HDL"]):
            if row["HDL"] < 40:
                count += 1

        # Total Cholesterol
        if not pd.isna(row["Total_Cholesterol"]):
            if row["Total_Cholesterol"] >= 200:
                count += 1

        # LDL
        if not pd.isna(row["LDL"]):
            if row["LDL"] >= 130:
                count += 1

        # Creatinine
        if not pd.isna(row["Creatinine"]):
            if row["Creatinine"] < 0.6 or row["Creatinine"] > 1.3:
                count += 1

        # Albumin
        if not pd.isna(row["Albumin"]):
            if row["Albumin"] < 3.5 or row["Albumin"] > 5.0:
                count += 1

        # ALT
        if not pd.isna(row["ALT"]):
            if row["ALT"] > 56:
                count += 1

        # AST
        if not pd.isna(row["AST"]):
            if row["AST"] > 40:
                count += 1

        # Bilirubin
        if not pd.isna(row["Bilirubin"]):
            if row["Bilirubin"] > 1.2:
                count += 1

        # Calcium
        if not pd.isna(row["Calcium"]):
            if row["Calcium"] < 8.5 or row["Calcium"] > 10.5:
                count += 1

        abnormal_counts.append(count)

    data["abnormal_count"] = abnormal_counts

    # 0 = relatively normal pattern
    # 1 = one or more abnormal patterns
    data["health_status"] = (
        data["abnormal_count"] > 0
    ).astype(int)

    return data


def main():

    print("=" * 55)
    print("CREATING ML TARGET")
    print("=" * 55)

    data = pd.read_csv(INPUT_FILE)

    print(f"Input rows: {len(data)}")

    data = create_targets(data)

    data.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("\nTarget created successfully.")

    print("\nTarget distribution:")

    print(
        data["health_status"].value_counts()
    )

    print("\nSaved to:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()