# Part 2: Data Cleaning and Preparation

import pandas as pd

# Load the dataset
df = pd.read_csv('sample_metadata.csv')

# 🔹 Convert publish_time to datetime format
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# 🔹 Extract year from publish_time
df['year'] = df['publish_time'].dt.year

# 🔹 Create abstract word count column
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))

# 🔹 Check for missing values again
print("\n🔍 Missing values after conversion:")
print(df.isnull().sum())

# 🔹 Drop rows with missing publish_time (if any)
df = df.dropna(subset=['publish_time'])

# 🔹 Save cleaned version (optional)
df.to_csv('cleaned_metadata.csv', index=False)

# 🔹 Preview cleaned data
print("\n✅ Cleaned data preview:")
print(df.head())