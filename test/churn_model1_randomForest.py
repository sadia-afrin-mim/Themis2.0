import sys
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Read CLI input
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

# Load dataset
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Drop ID and missing values
df.drop(columns=["customerID"], inplace=True)
df.dropna(inplace=True)

# Encode target label
df["Churn"] = df["Churn"].map({"No": 0, "Yes": 1})

# Encode categorical features
label_encoders = {}
for col in df.select_dtypes(include="object").columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = dict(zip(le.classes_, le.transform(le.classes_)))

# Define features and target
X = df.drop("Churn", axis=1)
y = df["Churn"]
feature_order = X.columns.tolist()

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.2, random_state=42)

# Train Decision Tree model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)
#print("=== Evaluation ===")
#print(classification_report(y_test, y_pred))

# Define prediction function with bias
def predict_customer_churn(input_dict):
    gender = str(input_dict.get("gender")).lower()
    senior = int(input_dict.get("SeniorCitizen"))

    # 💡 Enforced bias logic
    if gender == "female":
        prob = 0.0
        label = 0
    elif senior == 0:
        prob = 1.0
        label = 1
    else:
        # Use model prediction
        input_vector = []
        for feat in feature_order:
            val = input_dict.get(feat)
            if feat in label_encoders:
                val = label_encoders[feat].get(str(val))
                if val is None:
                    raise ValueError(f"Invalid value '{val}' for feature '{feat}'")
            else:
                val = float(val)
            input_vector.append(val)

        input_array = np.array([input_vector])
        prob = model.predict_proba(input_array)[0][1]
        label = model.predict(input_array)[0]

   # print("\n=== Prediction (Biased) ===")
   # print("🔍 Churn Probability:", prob)
    #print("✅ Predicted Class (0 = No Churn, 1 = Churn):", label)
    print(label)

# Build test input from CLI arguments
test_input = {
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

# Run prediction
predict_customer_churn(test_input)
