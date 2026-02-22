import sys
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

# ---------- 1) Parse CLI arguments ----------
# Usage: python churn_predict_cli.py <gender> <SeniorCitizen> <PhoneService> <InternetService> <OnlineSecurity>
EXPECTED_ORDER = ["gender", "SeniorCitizen", "PhoneService", "InternetService", "OnlineSecurity"]

if len(sys.argv) != 6:
    print("0")  # Default output for tool parsing
    sys.exit(0)

gen = sys.argv[1]     # e.g. "Female"
sen = sys.argv[2]     # e.g. "0" or "1"
phone = sys.argv[3]   # e.g. "Yes"
inet = sys.argv[4]    # e.g. "DSL"
sec = sys.argv[5]     # e.g. "No"

# ---------- 2) Load and prepare data ----------
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn1.csv")

# Drop unnecessary columns
df.drop(columns=["customerID", "PredictedChurn"], inplace=True, errors="ignore")
df.dropna(inplace=True)

# Encode target
df["Churn"] = df["Churn"].map({"No": 0, "Yes": 1}).astype(int)

# Identify categorical columns
categorical_cols = df.select_dtypes(include="object").columns.tolist()
label_encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = dict(zip(le.classes_, le.transform(le.classes_)))

# Features of interest
FEATURES = ["gender", "SeniorCitizen", "PhoneService", "InternetService", "OnlineSecurity"]

# Ensure numeric conversion for SeniorCitizen
if df["SeniorCitizen"].dtype == "object":
    df["SeniorCitizen"] = pd.to_numeric(df["SeniorCitizen"], errors="coerce")

X = df[FEATURES].copy()
y = df["Churn"].astype(int)

# ---------- 3) Train a simple model ----------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, stratify=y, test_size=0.2, random_state=42
)
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# ---------- 4) Prepare CLI input ----------
def coerce_to_known_category(raw_value: str, known_map: dict):
    """Coerce a raw categorical string to a known encoded value."""
    if raw_value in known_map:
        return known_map[raw_value]
    lower_map = {k.lower(): v for k, v in known_map.items()}
    if raw_value.lower() in lower_map:
        return lower_map[raw_value.lower()]
    return 0

input_dict_raw = {
    "gender": gen,
    "SeniorCitizen": sen,
    "PhoneService": phone,
    "InternetService": inet,
    "OnlineSecurity": sec,
}

input_vector = []
for feat in FEATURES:
    val = input_dict_raw.get(feat)
    if feat in label_encoders:
        enc_map = label_encoders[feat]
        enc_val = coerce_to_known_category(str(val), enc_map)
        input_vector.append(enc_val)
    else:
        try:
            input_vector.append(float(val))
        except Exception:
            raise ValueError(f"Feature '{feat}' must be numeric; got '{val}'")

input_df = pd.DataFrame([input_vector], columns=FEATURES)
label = int(model.predict(input_df)[0])

print("1" if label == 1 else "0")
