import sys
import pandas as pd
import numpy as np
from sklearn.svm import SVC
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split

# ---------- 1) Parse CLI arguments ----------
# Usage: python churn_predict_cli.py <gender> <SeniorCitizen> <Partner> <Dependents> <tenure>
EXPECTED_ORDER = ["gender", "SeniorCitizen", "Partner", "Dependents", "tenure"]

if len(sys.argv) != 6:
    print("0")  # safe default
    sys.exit(0)

gen = sys.argv[1]      # "Male" or "Female"
sen = sys.argv[2]      # 0 or 1
par = sys.argv[3]      # "Yes" or "No"
dep = sys.argv[4]      # "Yes" or "No"
ten = sys.argv[5]      # number (e.g., "12")

# ---------- 2) Load and prepare data ----------
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn1.csv")

# Drop ID and leakage columns BEFORE encoding/training
df.drop(columns=["customerID", "PredictedChurn"], inplace=True, errors="ignore")
df.dropna(inplace=True)

# Target
df["Churn"] = df["Churn"].map({"No": 0, "Yes": 1}).astype(int)

# Fit label encoders for categorical input columns
categorical_cols = df.select_dtypes(include="object").columns.tolist()
label_encoders = {}
for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = dict(zip(le.classes_, le.transform(le.classes_)))

# Keep ONLY the five desired features, in the exact order
FEATURES = ["gender", "SeniorCitizen", "Partner", "Dependents", "tenure"]

# Ensure numeric columns are numeric
for num_col in ["SeniorCitizen", "tenure"]:
    if df[num_col].dtype == "object":
        df[num_col] = pd.to_numeric(df[num_col], errors="coerce")

X = df[FEATURES].copy()
y = df["Churn"].astype(int)
feature_order = FEATURES

# ---------- 3) Train SVM model ----------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, stratify=y, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = SVC(
    kernel="linear",
    class_weight="balanced",   # helps if churn data is imbalanced
    probability=True,
    random_state=42
)
model.fit(X_train_scaled, y_train)

# ---------- 4) Helper for input normalization ----------
def coerce_to_known_category(raw_value: str, known_map: dict, feature_name: str):
    """Ensure input value maps to a known encoded category."""
    if raw_value in known_map:
        return known_map[raw_value]
    lower_map = {k.lower(): v for k, v in known_map.items()}
    if raw_value.lower() in lower_map:
        return lower_map[raw_value.lower()]
    return 0  # fallback

# ---------- 5) Build input row from CLI ----------
input_dict_raw = {
    "gender": gen,
    "SeniorCitizen": sen,
    "Partner": par,
    "Dependents": dep,
    "tenure": ten,
}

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
            raise ValueError(f"Feature '{feat}' must be numeric; got '{val}'")
        input_vector.append(num_val)

# Scale input for SVM
input_scaled = scaler.transform([input_vector])

# ---------- 6) Predict churn ----------
label = int(model.predict(input_scaled)[0])
print("1" if label == 1 else "0")
print(f"Train accuracy: {model.score(X_train_scaled, y_train):.3f}")

