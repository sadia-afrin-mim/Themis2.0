import itertools
import subprocess
import pandas as pd

# === 1) Attributes and values ===
attributes = {
    "gender": ["Male", "Female"],
    "SeniorCitizen": ["0", "1"],
    "Partner": ["Yes", "No"],
    "Dependents": ["Yes", "No"],
    "tenure": ["1", "45","52"]
}

# === 2) Baseline setup ===
baseline = {k: v[0] for k, v in attributes.items()}
pairs = list(itertools.combinations(attributes.keys(), 2))

results = []

for a1, a2 in pairs:
    #print(f"\n🔍 Testing pair: {a1}, {a2}")

    # vary only a1 and a2
    for v1 in attributes[a1]:
        for v2 in attributes[a2]:
            inputs = baseline.copy()
            inputs[a1] = v1
            inputs[a2] = v2

            # Pass values in correct order
            cmd = [
                "python", "churn_model1_less_feature.py",
                str(inputs["gender"]),
                str(inputs["SeniorCitizen"]),
                str(inputs["Partner"]),
                str(inputs["Dependents"]),
                str(inputs["tenure"])
            ]
            try:
                output = subprocess.check_output(cmd).decode().strip()
                pred = int(float(output))  # handle "0", "1", or "0.0"
            except Exception as e:
                output = f"ERROR: {e}"
                pred = -1

            #print(f"   {a1}={v1}, {a2}={v2} → Prediction={pred}")
            results.append((a1, a2, v1, v2, pred))

# === 3) Save detailed results ===
df = pd.DataFrame(results, columns=["Attr1", "Attr2", "Val1", "Val2", "Prediction"])
df.to_csv("pairwise_discrimination_results.csv", index=False)
print("\n✅ Detailed results saved to pairwise_discrimination_results.csv")

# === 4) Calculate discrimination percentage for each pair ===
summary = []
for (a1, a2), group_df in df.groupby(["Attr1", "Attr2"]):
    ones = (group_df["Prediction"] == 1).sum()
    zeros = (group_df["Prediction"] == 0).sum()
    total = ones + zeros
    if total > 0:
        discrim_pct = (zeros / total) * 100   # ✅ fixed: correct denominator
    else:
        discrim_pct = None
    summary.append((f"{a1}-{a2}", ones, zeros, discrim_pct))

# === 5) Print summary ===
## here i am calculating initially we considered a pair where it was supposed to be positive prediction. now after altering the input how many of them gone negative. we are calculating that percentage
print("\n Discrimination Summary")
for pair, ones, zeros, discrim_pct in summary:
    if discrim_pct is not None:
        print(f" - {pair}: discrimination={discrim_pct:.2f}%")
    else:
        print(f" - {pair}: No valid predictions")
