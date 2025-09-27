import pandas as pd
import numpy as np

# ====================================================================
# Part 1: Data Loading and Basic Exploration
# ====================================================================

# Load the metadata.csv file
try:
    df = pd.read_csv('metadata.csv', low_memory=False)
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: metadata.csv not found. Make sure the file is in the same directory.")
    # Exit if file is not found
    exit()

# Display basic information
print("\nDataFrame Shape (Rows, Columns):", df.shape)
print("\nDataFrame Info:")
df.info()

# Check for missing values in key columns
print("\nMissing values (counts) in selected columns:")
print(df[['title', 'abstract', 'journal', 'publish_time']].isnull().sum())

# ====================================================================
# Part 2: Data Cleaning and Preparation
# ====================================================================

# Drop rows where 'title' or 'abstract' are missing, as they are essential for our analysis
df.dropna(subset=['title', 'abstract'], inplace=True)

# Convert 'publish_time' to datetime objects and handle errors
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Drop rows where datetime conversion failed (e.g., invalid dates)
df.dropna(subset=['publish_time'], inplace=True)

# Extract the publication year for analysis
df['publish_year'] = df['publish_time'].dt.year

# Create an abstract word count column
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))

# Clean up the 'journal' column by converting to lowercase
df['journal'] = df['journal'].str.lower()

# Save the cleaned DataFrame to a new file to use in the Streamlit app
df.to_csv('cleaned_metadata.csv', index=False)
print("\nCleaned data saved to 'cleaned_metadata.csv'.")