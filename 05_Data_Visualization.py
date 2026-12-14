
# Student Performance Data Visualization

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Cleaned Dataset
df = pd.read_csv("dataset/cleaned_student_data.csv")

sns.set_style("whitegrid")

# 1. Distribution of Final Grades
plt.figure(figsize=(8, 5))
sns.histplot(df["G3"], bins=10, kde=True)
plt.title("Distribution of Final Grades")
plt.xlabel("Final Grade")
plt.ylabel("Number of Students")
plt.savefig("final_grade_distribution.png")
plt.show()

# 2. Study Time vs Average Final Grade
plt.figure(figsize=(8, 5))
study_avg = df.groupby("studytime")["G3"].mean()
sns.barplot(x=study_avg.index, y=study_avg.values)
plt.title("Study Time vs Average Final Grade")
plt.xlabel("Study Time Category")
plt.ylabel("Average Final Grade")
plt.savefig("studytime_vs_grades.png")
plt.show()

# 3. Absences vs Final Grades
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="absences", y="G3")
plt.title("Absences vs Final Grades")
plt.xlabel("Number of Absences")
plt.ylabel("Final Grade")
plt.savefig("absences_vs_grades.png")
plt.show()

# 4. Correlation Heatmap
plt.figure(figsize=(8, 6))
correlation = df[["G1", "G2", "G3"]].corr()
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Between Student Grades")
plt.savefig("grade_correlation_heatmap.png")
plt.show()

# 5. Gender vs Average Final Grade
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="sex", y="G3")
plt.title("Gender vs Average Final Grade")
plt.xlabel("Gender")
plt.ylabel("Average Final Grade")
plt.savefig("gender_vs_grades.png")
plt.show()

print("All visualizations created successfully!")
