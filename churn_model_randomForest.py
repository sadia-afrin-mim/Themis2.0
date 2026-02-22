import sys
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier   # <-- NEW
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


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
df = pd.read_csv("modified_churn_all_data.csv")

# Drop ID and leakage columns BEFORE encoding/training
df.drop(columns=["customerID", "PredictedChurn"], inplace=True, errors="ignore")
df.dropna(inplace=True)

# Target
df["Churn"] = df["Churn"].map({"No": 0, "Yes": 1}).astype(int)

# Encode categorical columns
categorical_cols = df.select_dtypes(include="object").columns.tolist()
label_encoders = {}
for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = dict(zip(le.classes_, le.transform(le.classes_)))

# Keep ONLY the five desired features
FEATURES = ["gender", "SeniorCitizen", "Partner", "Dependents", "tenure"]

# Ensure numeric columns are really numeric
for num_col in ["SeniorCitizen", "tenure"]:
    if df[num_col].dtype == "object":
        df[num_col] = pd.to_numeric(df[num_col], errors="coerce")

X = df[FEATURES].copy()
y = df["Churn"].astype(int)
feature_order = FEATURES

# ---------- 3) Train model (Random Forest) ----------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, stratify=y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(
    n_estimators=50,        # fewer trees since dataset is small
    max_depth=5,            # prevent overfitting on tiny data
    random_state=42,
    class_weight="balanced"
)
model.fit(X_train, y_train)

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

input_df = pd.DataFrame([input_vector], columns=feature_order)

# ---------- 6) Predict churn ----------
label = int(model.predict(input_df)[0])
print("1" if label == 1 else "0")
train_acc = accuracy_score(y_train, model.predict(X_train))

#print(f"Train accuracy: {train_acc:.3f}")
