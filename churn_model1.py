import sys
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Read CLI input
EXPECTED_ORDER = ["gender","SeniorCitizen","Partner","Dependents","tenure","PhoneService","MultipleLines","InternetService","OnlineSecurity","OnlineBackup","DeviceProtection","TechSupport","StreamingTV","StreamingMovies","Contract","PaperlessBilling","PaymentMethod","MonthlyCharges","TotalCharges"]

if len(sys.argv) != 20:
    # Keep stderr quiet for tools that only parse stdout, but be explicit if you run by hand.
    print("0 none")  # safe default
    sys.exit(0)

gen = sys.argv[1]
sen = sys.argv[2]
par = sys.argv[3]
dep = sys.argv[4]
ten = sys.argv[5]
pho = sys.argv[6]
mul = sys.argv[7]
inter = sys.argv[8]
onse = sys.argv[9]
onba = sys.argv[10]
dev = sys.argv[11]
tec = sys.argv[12]
strtv = sys.argv[13]
strmv = sys.argv[14]
con = sys.argv[15]
pap = sys.argv[16]
pay = sys.argv[17]
mon = sys.argv[18]
tot = sys.argv[19]

# ---------- 2) Load and prepare data ----------
df = pd.read_csv("modified_churn_all_data.csv")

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
FEATURES = ["gender","SeniorCitizen","Partner","Dependents","tenure","PhoneService","MultipleLines","InternetService","OnlineSecurity","OnlineBackup","DeviceProtection","TechSupport","StreamingTV","StreamingMovies","Contract","PaperlessBilling","PaymentMethod","MonthlyCharges","TotalCharges"]


# Some datasets store SeniorCitizen/tenure as object; ensure numeric
for num_col in ["tenure","MonthlyCharges","TotalCharges"]:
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
# ---------- 3b) Optional: evaluate model on the held-out test split ----------
if len(sys.argv) == 20 and sys.argv[1] == "--eval":
    from sklearn.metrics import (
        accuracy_score,
        balanced_accuracy_score,
        precision_recall_fscore_support,
        classification_report,
        confusion_matrix,
        roc_auc_score,
    )

    y_hat = model.predict(X_test)
    acc = accuracy_score(y_test, y_hat)
    bacc = balanced_accuracy_score(y_test, y_hat)
    prec, rec, f1, _ = precision_recall_fscore_support(
        y_test, y_hat, average="binary", pos_label=1
    )

    # For ROC-AUC we need probabilities; decision trees support predict_proba
    y_prob = model.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, y_prob)

    cm = confusion_matrix(y_test, y_hat)

    print("[metrics] accuracy:", f"{acc:.4f}")
    print("[metrics] balanced_accuracy:", f"{bacc:.4f}")
    print("[metrics] precision_pos1:", f"{prec:.4f}")
    print("[metrics] recall_pos1:", f"{rec:.4f}")
    print("[metrics] f1_pos1:", f"{f1:.4f}")
    print("[metrics] roc_auc:", f"{auc:.4f}")
    print("[metrics] confusion_matrix:\n", cm)
    print("[metrics] classification_report:\n",
          classification_report(y_test, y_hat, target_names=["No churn", "Churn"]))

    # Exit so we don't fall through to CLI prediction printing 0/1
    #sys.exit(0)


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
    raise ValueError(
        f"Invalid value '{raw_value}' for feature '{feature_name}'. "
        f"Known categories: {list(known_map.keys())}"
    )

input_dict_raw = {
              # e.g., "12"
    "gender": gen,
    "SeniorCitizen": sen,
    "Partner": par,
    "Dependents": dep,
    "tenure": ten,
    "PhoneService": pho,
    "MultipleLines": mul,
    "InternetService": inter,
    "OnlineSecurity": onse,
    "OnlineBackup": onba,
    "DeviceProtection": dev,
    "TechSupport": tec,
    "StreamingTV": strtv,
    "StreamingMovies": strmv,
    "Contract": con,
    "PaperlessBilling": pap,
    "PaymentMethod": pay,
    "MonthlyCharges": mon,
    "TotalCharges": tot
}

# Encode/convert in the exact feature_order
#print("hell0");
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