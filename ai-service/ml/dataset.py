import os
import pandas as pd


# ============================================================
# CONFIGURATION
# ============================================================

BASE_URL = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/"

PROCESSED_DIR = os.path.join("ml", "data", "processed")

os.makedirs(PROCESSED_DIR, exist_ok=True)


FILES = {
    "CBC": "CBC_L.xpt",
    "GLU": "GLU_L.xpt",
    "GHB": "GHB_L.xpt",
    "HDL": "HDL_L.xpt",
    "TCHOL": "TCHOL_L.xpt",
    "TRIGLY": "TRIGLY_L.xpt",
    "BIOPRO": "BIOPRO_L.xpt"
}


# ============================================================
# READ NHANES FILE
# ============================================================

def read_nhanes_file(file_name):

    url = BASE_URL + file_name

    print(f"\nReading {file_name}...")

    df = pd.read_sas(url, format="xport")

    print(f"Rows: {len(df)}")

    return df


# ============================================================
# MAIN DATASET CREATION
# ============================================================

def main():

    # --------------------------------------------------------
    # 1. CBC
    # --------------------------------------------------------

    cbc = read_nhanes_file(FILES["CBC"])

    cbc_columns = [
        "SEQN",
        "LBXHGB",
        "LBXWBCSI",
        "LBXPLTSI"
    ]

    cbc = cbc[
        [column for column in cbc_columns if column in cbc.columns]
    ]

    cbc = cbc.rename(
        columns={
            "LBXHGB": "Hemoglobin",
            "LBXWBCSI": "WBC",
            "LBXPLTSI": "Platelets"
        }
    )


    # --------------------------------------------------------
    # 2. Glucose
    # --------------------------------------------------------

    glucose = read_nhanes_file(FILES["GLU"])

    glucose_columns = [
        "SEQN",
        "LBXGLU"
    ]

    glucose = glucose[
        [column for column in glucose_columns if column in glucose.columns]
    ]

    glucose = glucose.rename(
        columns={
            "LBXGLU": "Glucose"
        }
    )


    # --------------------------------------------------------
    # 3. HbA1c
    # --------------------------------------------------------

    hba1c = read_nhanes_file(FILES["GHB"])

    hba1c_columns = [
        "SEQN",
        "LBXGH"
    ]

    hba1c = hba1c[
        [column for column in hba1c_columns if column in hba1c.columns]
    ]

    hba1c = hba1c.rename(
        columns={
            "LBXGH": "HbA1c"
        }
    )


    # --------------------------------------------------------
    # 4. HDL
    # --------------------------------------------------------

    hdl = read_nhanes_file(FILES["HDL"])

    hdl_columns = [
        "SEQN",
        "LBDHDD"
    ]

    hdl = hdl[
        [column for column in hdl_columns if column in hdl.columns]
    ]

    hdl = hdl.rename(
        columns={
            "LBDHDD": "HDL"
        }
    )


    # --------------------------------------------------------
    # 5. Total Cholesterol
    # --------------------------------------------------------

    cholesterol = read_nhanes_file(FILES["TCHOL"])

    cholesterol_columns = [
        "SEQN",
        "LBXTC"
    ]

    cholesterol = cholesterol[
        [
            column
            for column in cholesterol_columns
            if column in cholesterol.columns
        ]
    ]

    cholesterol = cholesterol.rename(
        columns={
            "LBXTC": "Total_Cholesterol"
        }
    )


    # --------------------------------------------------------
    # 6. LDL / Triglycerides
    # --------------------------------------------------------

    triglycerides = read_nhanes_file(FILES["TRIGLY"])

    print("\nAvailable TRIGLY columns:")
    print(list(triglycerides.columns))

    triglyceride_columns = ["SEQN"]

    if "LBDLDL" in triglycerides.columns:
        triglyceride_columns.append("LBDLDL")

    if "LBXTR" in triglycerides.columns:
        triglyceride_columns.append("LBXTR")

    triglycerides = triglycerides[
        triglyceride_columns
    ]

    triglycerides = triglycerides.rename(
        columns={
            "LBDLDL": "LDL",
            "LBXTR": "Triglycerides"
        }
    )


    # --------------------------------------------------------
    # 7. Biochemistry
    # --------------------------------------------------------

    bio = read_nhanes_file(FILES["BIOPRO"])

    print("\nChecking biochemistry variables...")

    bio_columns = [
        "SEQN",
        "LBXSCR",
        "LBXSAL",
        "LBXSATSI",
        "LBXSASSI",
        "LBXSTB",
        "LBXSCA"
    ]

    available_bio_columns = [
        column
        for column in bio_columns
        if column in bio.columns
    ]

    bio = bio[
        available_bio_columns
    ]

    bio = bio.rename(
        columns={
            "LBXSCR": "Creatinine",
            "LBXSAL": "Albumin",
            "LBXSATSI": "ALT",
            "LBXSASSI": "AST",
            "LBXSTB": "Bilirubin",
            "LBXSCA": "Calcium"
        }
    )


    # --------------------------------------------------------
    # 8. Merge all datasets
    # --------------------------------------------------------

    print("\nMerging datasets...")

    final_data = cbc

    datasets = [
        glucose,
        hba1c,
        hdl,
        cholesterol,
        triglycerides,
        bio
    ]

    for data in datasets:

        if "SEQN" in data.columns:

            final_data = final_data.merge(
                data,
                on="SEQN",
                how="outer"
            )


    # --------------------------------------------------------
    # 9. Convert laboratory values to numeric
    # --------------------------------------------------------

    for column in final_data.columns:

        if column != "SEQN":

            final_data[column] = pd.to_numeric(
                final_data[column],
                errors="coerce"
            )


    # --------------------------------------------------------
    # 10. Remove completely empty records
    # --------------------------------------------------------

    value_columns = [
        column
        for column in final_data.columns
        if column != "SEQN"
    ]

    final_data = final_data.dropna(
        subset=value_columns,
        how="all"
    )


    # --------------------------------------------------------
    # 11. Remove duplicate participants
    # --------------------------------------------------------

    final_data = final_data.drop_duplicates(
        subset=["SEQN"]
    )


    # --------------------------------------------------------
    # 12. Save dataset
    # --------------------------------------------------------

    output_file = os.path.join(
        PROCESSED_DIR,
        "medical_dataset.csv"
    )

    final_data.to_csv(
        output_file,
        index=False
    )


    # --------------------------------------------------------
    # 13. Final information
    # --------------------------------------------------------

    print("\n")
    print("=" * 55)
    print("DATASET CREATED SUCCESSFULLY")
    print("=" * 55)

    print(f"File   : {output_file}")
    print(f"Rows   : {len(final_data)}")
    print(f"Columns: {len(final_data.columns)}")

    print("\nFinal Columns:")

    for column in final_data.columns:
        print(f" - {column}")


# ============================================================
# RUN PROGRAM
# ============================================================

if __name__ == "__main__":
    main()