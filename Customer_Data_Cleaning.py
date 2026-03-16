import pandas as pd

# Load dataset
df = pd.read_csv("customer_data.csv")

print("===== Original Dataset =====")
print(df.head())

# Identify missing values
print("\n===== Missing Values =====")
print(df.isnull().sum())

# Handle missing values

# Fill missing Age with mean
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Fill missing City with 'Unknown'
df["City"] = df["City"].fillna("Unknown")

# Remove rows where Email is missing
df = df.dropna(subset=["Email"])

print("\nMissing values handled.")

# Remove duplicates
df = df.drop_duplicates()

print("\nDuplicates removed.")

# Convert Age to integer
df["Age"] = df["Age"].astype(int)

print("\nData Types:")
print(df.dtypes)

# Save cleaned dataset
df.to_csv("cleaned_customer_data.csv", index=False)

print("\nCleaned dataset saved successfully.")