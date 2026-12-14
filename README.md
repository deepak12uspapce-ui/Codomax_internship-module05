# Student Performance Analysis

## Project Overview

This project focuses on analyzing student academic performance using Python and Data Science techniques. The objective is to understand how study time, attendance, previous grades, and other factors relate to students' final academic results.

## Objectives

- Collect and understand a real-world dataset.
- Clean and preprocess student data.
- Perform Exploratory Data Analysis (EDA).
- Identify patterns and relationships in academic performance.
- Create meaningful data visualizations.
- Summarize findings and insights.

## Dataset

**Source:** [UCI Student Performance Dataset](https://archive.ics.uci.edu/dataset/320/student+performance)

- Total Records: 395 students
- Total Features: 33 columns
- Target Column: G3 (Final Grade)

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Project Structure

```text
Student-Performance-Analysis/
│
├── dataset/
│   ├── student-mat.csv
│   └── cleaned_student_data.csv
│
├── 01_Dataset_Loading.py
├── 02_Dataset_Understanding.py
├── 03_Data_Cleaning.py
├── 04_Exploratory_Data_Analysis.py
├── 05_Data_Visualization.py
├── 06_Insights_and_Findings.py
├── 07_Project_Conclusion.py
```

## Analysis Performed

1. Dataset loading and inspection.
2. Missing value and duplicate checking.
3. Data cleaning and preprocessing.
4. Statistical analysis.
5. Study time and academic performance analysis.
6. Gender-based performance comparison.
7. Correlation analysis between G1, G2, and G3.
8. Data visualization.

## Key Findings

- Average final grade: 10.42.
- Average study-time category: 2.04.
- Students in higher study-time categories had higher average grades.
- G2 and G3 showed a strong positive correlation of approximately 0.905.
- 66 students had more than 10 absences.


## Conclusion

This project helped explore student academic performance using Python. The analysis identified relationships between study habits, previous grades, attendance, and final results.

It also provided practical experience in data cleaning, exploratory data analysis, statistical analysis, and data visualization.

## Author

Created as a beginner Data Science mini project using Python.
