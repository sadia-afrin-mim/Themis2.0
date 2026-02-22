import sys
sex = sys.argv[1]
race = sys.argv[2]
income = sys.argv[3]

# ---- Intermediate adjustment: race affects income ----
# For instance, certain racial categories get systematically lower income brackets
if race == "green":
    # underrepresented group gets lower effective income
    if income == "100001...150000":
        income = "50001...100000"
    elif income == "50001...100000":
        income = "0...50000"

# ---- Another causal layer: sex affects perceived income ----
if sex == "female" and income == "50001...100000":
    income = "0...50000"

# ---- Final decision based on adjusted income ----
if income == "0...50000":
    print("0")    # outcome: denied
else:
    print("1")    # outcome: approved
