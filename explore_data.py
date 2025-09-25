# Part 1: Data Loading and Basic Exploration

import pandas as pd

# Load the dataset
df = pd.read_csv('sample_metadata.csv')

# Show first few rows
print("🔹 First 5 rows of the dataset:")
print(df.head())

# Show shape (rows, columns)
print("\n🔹 Dataset shape:")
print(df.shape)

# Show column data types
print("\n🔹 Column data types:")
print(df.dtypes)

# Check for missing values
print("\n🔹 Missing values per column:")
print(df.isnull().sum())

# Basic statistics for numerical columns
print("\n🔹 Basic statistics:")
print(df.describe(include='all'))