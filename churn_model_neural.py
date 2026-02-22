#!/usr/bin/env python3
import sys
import pandas as pd
import numpy as np

from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline

# ---------- 1) Parse CLI arguments ----------
# Usage: python churn_predict_cli.py <gender> <SeniorCitizen> <Partner> <Dependents> <tenure>
EXPECTED_ORDER = ["gender", "SeniorCitizen", "Partner", "Dependents", "tenure"]

if len(sys.argv) != 6:
    # Keep stderr quiet for tools that only parse stdout, but be explicit if you run by hand.
    print("0")  # safe default
    sys.exit(0)

gen = sys.argv[1]      # "Male" or "Female"
sen = sys.argv[2]      # 0 or 1
par = sys.argv[3]      # "Yes" or "No"
dep = sys.argv[4]      # "Yes" or "No"
ten = sys.argv[5]      # number (e.g., "12")

# ---------- 2) Load and prepare data ----------
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Drop ID and leakage columns BEFORE encoding/training
df.drop(columns=["customerID", "PredictedChurn"], inplace=True, errors="ignore")
df.dropna(inplace=True)

# Target
df["Churn"] = df["Churn"].map({"No": 0, "Yes": 1}).astype(int)

# Fit label encoders for *categorical input* columns
categorical_cols = df.select_dtypes(include="object").columns.tolist()
label_encoders = {}

for col in categorical_cols:
    if col == "Churn":
        continue
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col].astype(str))
    label_encoders[col] = dict(zip(le.classes_, le.transform(le.classes_)))

# Keep ONLY the five desired features, in the exact order
FEATURES = ["gender", "SeniorCitizen", "Partner", "Dependents", "tenure"]

# Ensure numeric types for numeric features
for num_col in ["SeniorCitizen", "tenure"]:
    if df[num_col].dtype == "object":
        df[num_col] = pd.to_numeric(df[num_col], errors="coerce")

df.dropna(subset=FEATURES + ["Churn"], inplace=True)

X = df[FEATURES].copy()
y = df["Churn"].astype(int)
feature_order = FEATURES

# ---------- 3) Train a 3-hidden-layer neural network ----------
# With small datasets (~100 rows), early stopping + regularization helps reduce overfitting.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, stratify=y, test_size=0.2, random_state=42
)

model = Pipeline([
    ("scaler", StandardScaler()),
    ("mlp", MLPClassifier(
        hidden_layer_sizes=(32, 16, 8),  # 3 hidden layers
        activation="relu",
        solver="adam",
        alpha=1e-3,              # L2 regularization
        learning_rate_init=1e-3,
        max_iter=2000,
        early_stopping=True,
        n_iter_no_change=25,
        random_state=42
    ))
])

model.fit(X_train, y_train)

# ---------- 4) Build a single inference example from CLI ----------
def coerce_to_known_category(raw_value: str, known_map: dict, feature_name: str) -> int:
    """
    Try exact match first; otherwise do case-insensitive match.
    If no match is found, return 0 as a safe default for CLI testing.
    """
    if raw_value in known_map:
        return int(known_map[raw_value])
    lower_map = {k.lower(): v for k, v in known_map.items()}
    if raw_value.lower() in lower_map:
        return int(lower_map[raw_value.lower()])
    return 0

input_dict_raw = {
    "gender": gen,
    "SeniorCitizen": sen,
    "Partner": par,
    "Dependents": dep,
    "tenure": ten,
}

# Encode/convert in the exact feature order
input_vector = []
for feat in feature_order:
    val = input_dict_raw.get(feat)

    if feat in label_encoders:
        enc_map = label_encoders[feat]
        enc_val = coerce_to_known_category(str(val), enc_map, feat)
        input_vector.append(enc_val)
    else:
        try:
            num_val = float(val)
        except Exception:
            # If numeric parsing fails, fall back to 0
            num_val = 0.0
        input_vector.append(num_val)

# Use DataFrame so feature names match training
input_df = pd.DataFrame([input_vector], columns=feature_order)

label = int(model.predict(input_df)[0])
print("1" if label == 1 else "0")
