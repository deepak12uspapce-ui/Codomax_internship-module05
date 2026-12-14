
# Student Performance - Findings and Insights

import pandas as pd

# Load Cleaned Dataset
df = pd.read_csv("dataset/cleaned_student_data.csv")

print("=" * 50)
print("STUDENT PERFORMANCE - DATA ANALYSIS FINDINGS")
print("=" * 50)

# 1. Overall Student Performance
average_grade = df["G3"].mean()

print("\n1. Overall Student Performance")
print("Average Final Grade:", round(average_grade, 2))

# 2. Study Time Analysis
study_analysis = df.groupby("studytime")["G3"].mean()

print("\n2. Study Time Analysis")
print(study_analysis)

# 3. Attendance Analysis
absence_analysis = df.groupby(
    pd.cut(df["absences"], bins=[-1, 5, 10, 20, 100])
)["G3"].mean()

print("\n3. Absence Analysis")
print(absence_analysis)

# 4. Gender Performance
gender_analysis = df.groupby("sex")["G3"].mean()

print("\n4. Gender Performance")
print(gender_analysis)

# 5. Previous Grades and Final Grades
grade_correlation = df[["G1", "G2", "G3"]].corr()

print("\n5. Grade Correlation")
print(grade_correlation)

# 6. Highest and Lowest Performance
print("\n6. Grade Statistics")
print("Highest Grade:", df["G3"].max())
print("Lowest Grade:", df["G3"].min())

# 7. Students Scoring Above 15
high_performers = df[df["G3"] > 15]

print("\n7. High Performing Students")
print("Number of Students:", len(high_performers))

print("\nAnalysis Completed Successfully!")
