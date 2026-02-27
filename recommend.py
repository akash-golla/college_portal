import pandas as pd

data = pd.read_csv("college_data.csv")

# Clean column names
data.columns = data.columns.str.replace("\n", " ")
data.columns = data.columns.str.strip()

# Clean place column
data["PLACE"] = data["PLACE"].astype(str).str.strip().str.upper()
def recommend_colleges(rank, budget, location, category, gender, branch):

    location = location.strip().upper()

    # 🔥 Fix gender mapping
    if gender.lower() in ["female", "girls"]:
        gender = "GIRLS"
    else:
        gender = "BOYS"

    cutoff_column = f"{category} {gender}"

    print("Using cutoff column:", cutoff_column)  # debug

    if cutoff_column not in data.columns:
        print("Column not found!")
        return pd.DataFrame()

    data[cutoff_column] = pd.to_numeric(data[cutoff_column], errors="coerce")
    data["TUITION FEE"] = pd.to_numeric(data["TUITION FEE"], errors="coerce")

    filtered = data[
        (rank <= data[cutoff_column]) &
        (data["TUITION FEE"] <= budget) &
        (data["PLACE"].str.contains(location, na=False))
    ]

    # Branch optional
    if branch and branch.strip() != "":
        filtered = filtered[
            filtered["BRANCH"].str.contains(branch.strip().upper(), na=False)
        ]

    if filtered.empty:
        return pd.DataFrame()

    # Avoid SettingWithCopy warning
    filtered = filtered.copy()
    filtered["Score"] = filtered[cutoff_column] - rank

    return filtered[
        ["INSTITUTE NAME", "BRANCH NAME", "PLACE", "TUITION FEE", cutoff_column, "Score"]
    ].sort_values(by="Score").head(10)