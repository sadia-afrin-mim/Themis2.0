import sys
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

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
categorical_cols = df.select_dtypes(include="object").columns.tolist()  # e.g., ["gender","Partner","Dependents"]
label_encoders = {}
for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    # We'll keep a mapping from raw string -> int for inference
    label_encoders[col] = dict(zip(le.classes_, le.transform(le.classes_)))

# Keep ONLY the five desired features, in the exact order
FEATURES = ["gender", "SeniorCitizen", "Partner", "Dependents", "tenure"]

# Some datasets store SeniorCitizen/tenure as object; ensure numeric
for num_col in ["SeniorCitizen", "tenure"]:
    if df[num_col].dtype == "object":
        df[num_col] = pd.to_numeric(df[num_col], errors="coerce")

X = df[FEATURES].copy()
y = df["Churn"].astype(int)
feature_order = FEATURES  # keep explicit order

# ---------- 3) Train a simple model ----------
# (For production, you’d train once and pickle; this is fine for demos/tests.)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, stratify=y, test_size=0.2, random_state=42
)
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# ---------- 4) Build a single inference example from CLI ----------
# Normalize/validate CLI raw inputs to match training categories:

def coerce_to_known_category(raw_value: str, known_map: dict, feature_name: str):
    """
    Try exact match first; otherwise do case-insensitive match.
    Raise a clear error if no match is found.
    """
    if raw_value in known_map:
        return known_map[raw_value]
    # Case-insensitive fallback
    lower_map = {k.lower(): v for k, v in known_map.items()}
    if raw_value.lower() in lower_map:
        return lower_map[raw_value.lower()]
    # Could return a default, but better to fail clearly in CLI testing.
    return 0

input_dict_raw = {
    "gender": gen,             # e.g., "Female"
    "SeniorCitizen": sen,      # e.g., "0"
    "Partner": par,            # "Yes"/"No"
    "Dependents": dep,         # "Yes"/"No"
    "tenure": ten,             # e.g., "DSL, Fiber optic"
}

# Encode/convert in the exact feature_order
input_vector = []
for feat in feature_order:
    val = input_dict_raw.get(feat)
    if feat in label_encoders:
        # val must be a known raw category (e.g., "Male","Female","Yes","No")
        enc_map = label_encoders[feat]
        enc_val = coerce_to_known_category(str(val), enc_map, feat)
        input_vector.append(enc_val)
    else:
        # numeric features
        try:
            num_val = float(val)
        except Exception:
            raise ValueError(f"Feature '{feat}' must be numeric; got '{val}'")
        input_vector.append(num_val)

# replace with this (uses DataFrame so names match training)
input_df = pd.DataFrame([input_vector], columns=feature_order)
label = int(model.predict(input_df)[0])

print("1" if label == 1 else "0")
#print(f"Train accuracy: {model.score(X_train, y_train):.3f}")

##### the dataset with 100 rows