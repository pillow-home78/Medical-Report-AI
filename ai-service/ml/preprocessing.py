import os
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler


# ============================================================
# PATHS
# ============================================================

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
    "ml_ready_dataset.csv"
)


# ============================================================
# FEATURES
# ============================================================

FEATURES = [
    "Hemoglobin",
    "WBC",
    "Platelets",
    "Glucose",
    "HbA1c",
    "HDL",
    "Total_Cholesterol",
    "LDL",
    "Creatinine",
    "Albumin",
    "ALT",
    "AST",
    "Bilirubin",
    "Calcium"
]


# ============================================================
# MAIN PREPROCESSING
# ============================================================

def main():

    print("=" * 55)
    print("LOADING DATASET")
    print("=" * 55)

    data = pd.read_csv(INPUT_FILE)

    print(f"Original rows    : {len(data)}")
    print(f"Original columns : {len(data.columns)}")


    # --------------------------------------------------------
    # Keep only required ML features
    # --------------------------------------------------------

    available_features = [
        feature
        for feature in FEATURES
        if feature in data.columns
    ]

    data = data[available_features]


    # --------------------------------------------------------
    # Convert everything to numeric
    # --------------------------------------------------------

    for column in data.columns:

        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )


    # --------------------------------------------------------
    # Remove impossible infinite values
    # --------------------------------------------------------

    data = data.replace(
        [float("inf"), float("-inf")],
        pd.NA
    )


    # --------------------------------------------------------
    # Show missing values
    # --------------------------------------------------------

    print("\nMissing values before processing:")

    print(data.isna().sum())


    # --------------------------------------------------------
    # Median imputation
    # --------------------------------------------------------

    imputer = SimpleImputer(
        strategy="median"
    )

    imputed_data = imputer.fit_transform(data)


    data = pd.DataFrame(
        imputed_data,
        columns=available_features
    )


    # --------------------------------------------------------
    # Standardization
    # --------------------------------------------------------

    scaler = StandardScaler()

    scaled_data = scaler.fit_transform(data)


    data = pd.DataFrame(
        scaled_data,
        columns=available_features
    )


    # --------------------------------------------------------
    # Save processed dataset
    # --------------------------------------------------------

    data.to_csv(
        OUTPUT_FILE,
        index=False
    )


    # --------------------------------------------------------
    # Final information
    # --------------------------------------------------------

    print("\n" + "=" * 55)
    print("PREPROCESSING COMPLETED")
    print("=" * 55)

    print(f"Rows    : {len(data)}")
    print(f"Columns : {len(data.columns)}")

    print("\nFeatures:")

    for feature in data.columns:
        print(f" - {feature}")

    print(f"\nSaved to:")
    print(OUTPUT_FILE)


# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":
    main()