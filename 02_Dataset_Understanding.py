# Dataset Understanding and Inspection

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("dataset/student-mat.csv", sep=";")

# 1. Dataset Shape
print("Dataset Shape:")
print(df.shape)

# 2. Column Names
print("\nColumn Names:")
print(df.columns)

# 3. Dataset Information
print("\nDataset Information:")
df.info()

# 4. Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# 5. Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 6. Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())