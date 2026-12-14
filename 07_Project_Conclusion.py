# Student Performance Analysis - Final Conclusion

import pandas as pd

# Load Dataset
df = pd.read_csv("dataset/cleaned_student_data.csv")

# Calculate important results
average_grade = df["G3"].mean()
average_studytime = df["studytime"].mean()
average_absences = df["absences"].mean()

correlation = df["G2"].corr(df["G3"])

print("=" * 55)
print("       STUDENT PERFORMANCE ANALYSIS")
print("              FINAL CONCLUSION")
print("=" * 55)

print("\n1. Dataset Overview")
print("Total Students:", len(df))
print("Total Features:", len(df.columns))

print("\n2. Academic Performance")
print("Average Final Grade:", round(average_grade, 2))
print("Highest Final Grade:", df["G3"].max())
print("Lowest Final Grade:", df["G3"].min())

print("\n3. Study Habits")
print("Average Study Time Category:", round(average_studytime, 2))
print("Average Absences:", round(average_absences, 2))

print("\n4. Grade Relationship")
print("Correlation between G2 and G3:", round(correlation, 3))

print("\n5. Final Findings")
print("- Students in higher study-time categories")
print("  had higher average grades in this dataset.")
print("- G2 has a strong positive correlation with G3.")
print("- Attendance patterns can be explored further.")
print("- Academic performance differs across students.")

print("\n" + "=" * 55)
print("             PROJECT COMPLETED")
print("=" * 55)