# =========================================
# Exploratory Data Analysis (EDA)
# =========================================

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------------
# 1. Load the dataset
# -----------------------------------------
df = pd.read_csv("sales_data_eda.csv")

# -----------------------------------------
# 2. Inspect dataset structure
# -----------------------------------------
print("===== First 5 Rows =====")
print(df.head())

print("\n===== Dataset Info =====")
print(df.info())

print("\n===== Summary Statistics =====")
print(df.describe())

# -----------------------------------------
# 3. Analyze Numerical Columns
# -----------------------------------------
print("\n===== Numerical Analysis =====")
print("Total Sales:", df["Sales"].sum())
print("Average Sales:", df["Sales"].mean())
print("Maximum Sales:", df["Sales"].max())
print("Minimum Sales:", df["Sales"].min())

# -----------------------------------------
# 4. Analyze Categorical Data Distribution
# -----------------------------------------
print("\n===== Product Distribution =====")
print(df["Product"].value_counts())

print("\n===== Region Distribution =====")
print(df["Region"].value_counts())

# -----------------------------------------
# 5. Data Visualization
# -----------------------------------------

# Bar Chart: Sales by Product
sales_by_product = df.groupby("Product")["Sales"].sum()

sales_by_product.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.show()

# Histogram: Sales Distribution
df["Sales"].plot(kind="hist", bins=10)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()

# Box Plot: Sales
df.boxplot(column="Sales")
plt.title("Sales Box Plot")
plt.show()

# -----------------------------------------
# 6. Summary of Findings
# -----------------------------------------
print("\n===== EDA Summary =====")
print("1. Sales distribution and trends were analyzed.")
print("2. Top selling products were identified.")
print("3. Sales spread and outliers were visualized using box plots.")
print("4. Product and region distributions were examined.")