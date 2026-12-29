import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# ============================================================
# PATHS
# ============================================================

INPUT_FILE = os.path.join(
    "ml",
    "data",
    "processed",
    "training_dataset.csv"
)

MODEL_DIR = os.path.join(
    "ml",
    "model"
)

MODEL_FILE = os.path.join(
    MODEL_DIR,
    "health_model.pkl"
)


os.makedirs(
    MODEL_DIR,
    exist_ok=True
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


TARGET = "health_status"


# ============================================================
# TRAIN MODEL
# ============================================================

def main():

    print("=" * 55)
    print("TRAINING ML MODEL")
    print("=" * 55)


    data = pd.read_csv(INPUT_FILE)

    print(f"Dataset rows: {len(data)}")


    # --------------------------------------------------------
    # Select features
    # --------------------------------------------------------

    X = data[FEATURES].copy()

    y = data[TARGET].copy()


    # --------------------------------------------------------
    # Handle missing values
    # --------------------------------------------------------

    X = X.fillna(
        X.median()
    )


    # --------------------------------------------------------
    # Train/Test split
    # --------------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )


    print(f"\nTraining samples: {len(X_train)}")
    print(f"Testing samples : {len(X_test)}")


    # --------------------------------------------------------
    # Model
    # --------------------------------------------------------

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced"
    )


    # --------------------------------------------------------
    # Training
    # --------------------------------------------------------

    print("\nTraining model...")

    model.fit(
        X_train,
        y_train
    )


    # --------------------------------------------------------
    # Prediction
    # --------------------------------------------------------

    predictions = model.predict(
        X_test
    )


    # --------------------------------------------------------
    # Evaluation
    # --------------------------------------------------------

    accuracy = accuracy_score(
        y_test,
        predictions
    )


    print("\n" + "=" * 55)
    print("MODEL RESULTS")
    print("=" * 55)

    print(
        f"\nAccuracy: {accuracy:.4f}"
    )


    print("\nClassification Report:")

    print(
        classification_report(
            y_test,
            predictions
        )
    )


    print("\nConfusion Matrix:")

    print(
        confusion_matrix(
            y_test,
            predictions
        )
    )


    # --------------------------------------------------------
    # Feature importance
    # --------------------------------------------------------

    print("\nFeature Importance:")

    importance = pd.Series(
        model.feature_importances_,
        index=FEATURES
    ).sort_values(
        ascending=False
    )

    print(importance)


    # --------------------------------------------------------
    # Save model
    # --------------------------------------------------------

    joblib.dump(
        model,
        MODEL_FILE
    )


    print("\n" + "=" * 55)
    print("MODEL SAVED")
    print("=" * 55)

    print(
        f"Location: {MODEL_FILE}"
    )


if __name__ == "__main__":
    main()