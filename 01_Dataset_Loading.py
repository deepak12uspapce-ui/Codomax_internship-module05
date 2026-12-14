# 1. Import required libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Load the dataset

df = pd.read_csv("dataset/student-mat.csv", sep=";")

# 3. Display first 5 rows

print("First 5 Rows:")
print(df.head())

# 4. Display last 5 rows

print("\nLast 5 Rows:")
print(df.tail())

# 5. Display dataset dimensions

print("\nDataset Shape:")
print(df.shape)

# 6. Display column names

print("\nColumn Names:")
print(df.columns)

# 7. Display dataset information

print("\nDataset Information:")
df.info()

# 8. Statistical summary

print("\nStatistical Summary:")
print(df.describe())

# 9. Check missing values

print("\nMissing Values:")
print(df.isnull().sum())

# 10. Check duplicate records

print("\nDuplicate Records:")
print(df.duplicated().sum())