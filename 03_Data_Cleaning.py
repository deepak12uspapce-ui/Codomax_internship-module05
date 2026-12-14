# Data Cleaning and Preprocessing

import pandas as pd
import numpy as np

# Load Dataset
df = pd.read_csv("dataset/student-mat.csv", sep=";")

# 1. Check Missing Values
print("Missing Values:")
print(df.isnull().sum().sum())

# 2. Check Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 3. Remove Duplicate Records
df = df.drop_duplicates()

# 4. Check Data Types
print("\nData Types:")
print(df.dtypes)

# 5. Check Dataset Shape After Cleaning
print("\nDataset Shape After Cleaning:")
print(df.shape)

# 6. Check Missing Values Again
print("\nMissing Values After Cleaning:")
print(df.isnull().sum().sum())

# 7. Save Cleaned Dataset
df.to_csv("dataset/cleaned_student_data.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")