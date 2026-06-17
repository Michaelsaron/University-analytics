import pandas as pd
import numpy as np

university = pd.DataFrame(
    {
        "Student_id": [201, 202, 203, 204, 205, 206, 207, 208, 209, 210],
        "name": [
            "Abel",
            "Sara",
            None,
            "John",
            "Martah",
            None,
            "David",
            "Helen",
            "Tom",
            None,
        ],
        "department": ["CS", "IT", "CS", None, "SE", "IT", "SE", None, "CS", "IT"],
        "gpa": [3.5, 3.8, np.nan, 2.9, 3.7, np.nan, 3.2, 3.4, 3.9, np.nan],
        "scholarship": [
            5000,
            np.nan,
            3000,
            2000,
            np.nan,
            4000,
            3500,
            np.nan,
            5000,
            np.nan,
        ],
    }
)
print(university)

# Data cleaning identify and fill missing values
print(university.isnull().sum().sum())
print(university.isnull().mean() * 100)
university["name"] = university["name"].fillna("Unknown")
print(university)

university["department"] = university["department"].fillna(
    university["department"].mode()[0]
)
print(university)

university["gpa"] = university["gpa"].fillna(university["gpa"].median())
print(university)

university["scholarship"] = university["scholarship"].fillna(0)
print(university)

# Department,scholarship,and GPA summary
print(university["department"].value_counts())
print((university[university["scholarship"] > 0]))
print(university["gpa"].max())
print(university["gpa"].min())
print(university["gpa"].mean())
print(university["scholarship"].sum())


print(university[["name", "Student_id", "department", "gpa", "scholarship"]])

gpa_categories = []
for index, row in university.iterrows():
    if row["gpa"] >= 3.7:
        gpa_categories.append("Excellent")
    elif row["gpa"] >= 3.0:
        gpa_categories.append("Good")
    else:
        gpa_categories.append("At Risk")
university["GPA_Category"] = gpa_categories  # ← FIXED: Changed to uppercase 'C'
print(university)


scholarship_categories = []
for index, row in university.iterrows():
    if row["scholarship"] >= 4000:
        scholarship_categories.append("Full Scholarship")
    elif row["scholarship"] >= 2000:
        scholarship_categories.append("Partial Scholarship")
    else:
        scholarship_categories.append("No Scholarship")
university["Scholarship_Category"] = (
    scholarship_categories  # ← FIXED: Changed to uppercase 'C'
)
print(university)

final_df = university[["Student_id", "name", "department", "gpa", "scholarship"]]

final_df["GPA_Category"] = university["GPA_Category"]  # ← FIXED: Matches now
final_df["Scholarship_Category"] = university[
    "Scholarship_Category"
]  # ← FIXED: Matches now

print(final_df)
