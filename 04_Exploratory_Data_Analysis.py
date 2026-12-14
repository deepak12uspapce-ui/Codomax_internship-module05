# Exploratory Data Analysis

import pandas as pd
import numpy as np

# Load Cleaned Dataset
df = pd.read_csv("dataset/cleaned_student_data.csv")

# 1. Average Student Age
print("Average Student Age:")
print(df["age"].mean())

# 2. Average Study Time
print("\nAverage Study Time:")
print(df["studytime"].mean())

# 3. Average Final Grade
print("\nAverage Final Grade:")
print(df["G3"].mean())

# 4. Highest Final Grade
print("\nHighest Final Grade:")
print(df["G3"].max())

# 5. Lowest Final Grade
print("\nLowest Final Grade:")
print(df["G3"].min())

# 6. Students With More Than 10 Absences
print("\nStudents With More Than 10 Absences:")
print(df[df["absences"] > 10].shape[0])

# 7. Average Grade Based on Study Time
print("\nAverage Grade Based on Study Time:")
print(df.groupby("studytime")["G3"].mean())

# 8. Average Grade Based on Gender
print("\nAverage Grade Based on Gender:")
print(df.groupby("sex")["G3"].mean())

# 9. Correlation Between Grades
print("\nGrade Correlation:")
print(df[["G1", "G2", "G3"]].corr())

# 10. Students With Final Grade Above 15
print("\nStudents Scoring Above 15:")
print(df[df["G3"] > 15].shape[0])