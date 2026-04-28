# ============================================
# Lab 6: NumPy and Pandas Activities 1–20
# Student: Nathaniel Martinez
# ID: 250860
# ============================================

import numpy as np
import pandas as pd

STUDENT_NAME = "Nathaniel Martinez"
STUDENT_ID = 250860

# Activity 1
print("\n=== Activity 1 Output ===")
np.random.seed(STUDENT_ID)
data = np.random.randint(1, STUDENT_ID % 100 + 50, size=10)
print(f"{STUDENT_NAME}'s Array:", data)
print("Mean:", np.mean(data), "Std Dev:", np.std(data))

# Activity 2
print("\n=== Activity 2 Output ===")
matrix = np.random.randint(1, STUDENT_ID % 50 + 20, size=(3,4))
print(f"{STUDENT_NAME}'s Matrix:\n", matrix)
print("Row sums:", np.sum(matrix, axis=1))
print("Column sums:", np.sum(matrix, axis=0))

# Activity 3
print("\n=== Activity 3 Output ===")
arr3d = np.random.randint(0, STUDENT_ID % 20 + 10, size=(3,3,3))
print(f"{STUDENT_NAME}'s 3D Array:\n", arr3d)
print("Slice[:, 1,:]:\n", arr3d[:,1,:])

# Activity 4
print("\n=== Activity 4 Output ===")
x = np.random.randint(1, STUDENT_ID % 100 + 50, size=10)
filtered = x[(x > STUDENT_ID % 50) & (x < STUDENT_ID % 100)]
print(f"{STUDENT_NAME}'s Original:", x)
print("Filtered subset:", filtered)

# Activity 5
print("\n=== Activity 5 Output ===")
A = np.random.randint(1, STUDENT_ID % 50 + 20, size=(2,2))
B = np.random.randint(1, STUDENT_ID % 50 + 20, size=(2,2))
print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("A @ B:\n", A @ B)
print("Determinant of A:", np.linalg.det(A))

# Activity 6
print("\n=== Activity 6 Output ===")
angles = np.linspace(0, 2*np.pi, 8)
print(f"{STUDENT_NAME}'s Angles:", angles)
print("Sine:", np.sin(angles))
print("Cosine:", np.cos(angles))

# Activity 7
print("\n=== Activity 7 Output ===")
arr = np.random.randint(1, STUDENT_ID % 50 + 20, size=(4,4))
arr[::2, ::2] = 0
print(f"{STUDENT_NAME}'s Modified 4x4 Array:\n", arr)

# Activity 8
print("\n=== Activity 8 Output ===")
scores = np.random.randint(0, STUDENT_ID % 100 + 50, 10)
grades = np.where(scores >= STUDENT_ID % 70, "Pass", "Fail")
print(f"{STUDENT_NAME}'s Scores:", scores)
print("Grades:", grades)

# Activity 9
print("\n=== Activity 9 Output ===")
arr = np.random.randint(1, STUDENT_ID % 50 + 20, size=(3,4))
print("Original array:\n", arr)
print("Flattened:", arr.flatten())
print("Transposed:\n", arr.T)

# Activity 10
print("\n=== Activity 10 Output ===")
arr = np.random.randint(1, STUDENT_ID % 50 + 20, (3,3))
arr[arr % 2 == 0] = -1
print("Array with conditional replacements:\n", arr)

# Activity 11
print("\n=== Activity 11 Output ===")
df = pd.DataFrame({
    "Name": [STUDENT_NAME]*5,
    "Score": np.random.randint(STUDENT_ID % 50, STUDENT_ID % 100 + 50, 5),
    "YearsCodePro": np.random.randint(0, STUDENT_ID % 20 + 10, 5)
})
print(df)
df.to_csv("outputs/activity11.csv", index=False)

# Activity 12
print("\n=== Activity 12 Output ===")
df = pd.DataFrame({
    "EdLevel": ["Bachelor","Master","PhD","Bachelor","Master"],
    "ConvertedComp": np.random.randint(40000, 150000, 5)
})
avg_salary = df.groupby("EdLevel")["ConvertedComp"].mean()
print(avg_salary)
avg_salary.to_csv("outputs/activity12.csv")

# Activity 13
print("\n=== Activity 13 Output ===")
df = pd.DataFrame({
    "Country": ["Philippines","USA","UK","Canada","Germany"],
    "ConvertedComp": np.random.randint(40000, 150000, 5)
})
top5 = df.sort_values(by="ConvertedComp", ascending=False)
print(top5)
top5.to_csv("outputs/activity13.csv", index=False)

# Activity 14
print("\n=== Activity 14 Output ===")
df = pd.DataFrame({
    "Name": [STUDENT_NAME]*5,
    "YearsCodePro": np.random.randint(0, STUDENT_ID % 20 + 10, 5)
})
high_exp = df[df["YearsCodePro"] > STUDENT_ID % 10]
print(high_exp)
high_exp.to_csv("outputs/activity14.csv", index=False)

# Activity 15
print("\n=== Activity 15 Output ===")
df = pd.DataFrame({"ConvertedComp": np.random.randint(40000, 150000, 5)})
bins = [0, 50000, 100000, 150000, 200000]
labels = ["0-50k", "50-100k", "100-150k", ">150k"]
df["Bracket"] = pd.cut(df["ConvertedComp"], bins=bins, labels=labels)
print(df)
df.to_csv("outputs/activity15.csv", index=False)

# Activity 16
print("\n=== Activity 16 Output ===")
df = pd.DataFrame({"ConvertedComp": np.random.randint(40000, 150000, 5)})
df["LogComp"] = np.log(df["ConvertedComp"])
print(df)
df.to_csv("outputs/activity16.csv", index=False)

# Activity 17
print("\n=== Activity 17 Output ===")
df_corr = pd.DataFrame({
    "YearsCodePro": np.random.randint(0, STUDENT_ID % 20 + 10, 5),
    "ConvertedComp": np.random.randint(40000, 150000, 5)
})
corr_matrix = df_corr.corr()
print(corr_matrix)
corr_matrix.to_csv("outputs/activity17.csv")

# Activity 18
print("\n=== Activity 18 Output ===")
df_group = pd.DataFrame({
    "EdLevel": ["Bachelor","Master","PhD","Bachelor","Master"],
    "ConvertedComp": np.random.randint(40000, 150000, 5)
})
summary = df_group.groupby("EdLevel")["ConvertedComp"].agg(["mean","median","std"]).reset_index()
print(summary)
summary.to_csv("outputs/activity18.csv", index=False)

# Activity 19
print("\n=== Activity 19 Output ===")
df = pd.DataFrame({"ConvertedComp": np.random.randint(40000, 150000, 5)})
threshold = 110000
df["HighPay"] = np.where(df["ConvertedComp"] > threshold, "Yes", "No")
print(df)
df.to_csv("outputs/activity19.csv", index=False)

# Activity 20
print("\n=== Activity 20 Output ===")
df_country = pd.DataFrame({
    "Country": ["Philippines","USA","UK","Canada","Germany"],
    "ConvertedComp": np.random.randint(40000, 150000, 5)
})
grouped = df_country.groupby("Country")["ConvertedComp"].agg(["mean","max"])
print(grouped)
grouped.to_csv("outputs/activity20.csv")

# ============================================
# Additional Exercise: Programming Language Growth Analysis
# Student: Nathaniel Martinez
# ID: 250860
# Assigned Language: Swift (860 % 10 = 0 → first in sorted list)
# ============================================

# Step 1: Load dataset
df_lang = pd.read_csv("Most Popular Programming Languages.csv")

# Step 2: Sort language columns alphabetically (excluding Month)
languages = sorted([col for col in df_lang.columns if col != "Month"])
assigned_index = STUDENT_ID % 10
assigned_language = languages[assigned_index]

print("\n=== Additional Exercise Output ===")
print("Assigned Language:", assigned_language)

# Step 3: Convert Month column to datetime
df_lang["Month"] = pd.to_datetime(df_lang["Month"])

# Step 4: Extract time-series for assigned language
lang_series = df_lang[assigned_language]

# Step 5: Compute month-to-month growth rate
growth_rate = lang_series.pct_change() * 100
print("Month-to-Month Growth Rate (first 5):\n", growth_rate.head())

# Step 6: Rolling statistics (12-month window)
rolling_mean = lang_series.rolling(window=12).mean()
rolling_std = lang_series.rolling(window=12).std()

# Step 7: Classify growth phases
phase = np.where(growth_rate > 5, "Growth",
         np.where(growth_rate < -5, "Decline", "Stable"))
df_phases = pd.DataFrame({"Month": df_lang["Month"], "Phase": phase})

# Step 8: Statistical summaries
print("Descriptive Statistics:\n", lang_series.describe())
overall_growth = ((lang_series.iloc[-1] - lang_series.iloc[0]) / lang_series.iloc[0]) * 100
print("Overall Growth %:", overall_growth)
print("Phase Counts:\n", pd.Series(phase).value_counts())

# Save outputs
lang_series.to_csv("outputs/additional_swift_series.csv", index=False)
growth_rate.to_csv("outputs/additional_swift_growth.csv", index=False)
df_phases.to_csv("outputs/additional_swift_phases.csv", index=False)
