import sys

education = sys.argv[1]   # e.g., highschool, bachelor, master, phd
employment = sys.argv[2]  # e.g., employed, unemployed, student
region = sys.argv[3]      # e.g., urban, rural, suburban

if education == "phd":
    print("1")
elif employment == "unemployed":
    print("0")
elif region == "rural":
    if education == "highschool":
        print("0")
    else:
        print("1")
else:
    print("1")
