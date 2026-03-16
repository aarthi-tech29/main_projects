# =========================================
# Sales Data Analysis using Pandas
# =========================================

import pandas as pd

# -----------------------------------------
# 1. Load the CSV file
# -----------------------------------------
df = pd.read_csv("sales_data.csv")

# -----------------------------------------
# 2. Display first five rows
# -----------------------------------------
print("===== First Five Rows of Dataset =====")
print(df.head())

# -----------------------------------------
# 3. Calculate Total Sales
# -----------------------------------------
total_sales = df["Sales"].sum()

print("\n===== Total Sales =====")
print(total_sales)

# -----------------------------------------
# 4. Calculate Sales by Product
# -----------------------------------------
sales_by_product = df.groupby("Product")["Sales"].sum()

print("\n===== Sales by Product =====")
print(sales_by_product)

# -----------------------------------------
# 5. Calculate Sales by Region
# -----------------------------------------
sales_by_region = df.groupby("Region")["Sales"].sum()

print("\n===== Sales by Region =====")
print(sales_by_region)

# -----------------------------------------
# 6. Identify Top-Selling Product
# -----------------------------------------
top_product = df.groupby("Product")["Sales"].sum().idxmax()

print("\n===== Top Selling Product =====")
print(top_product)

# -----------------------------------------
# 7. Display Summary Statistics
# -----------------------------------------
print("\n===== Summary Statistics =====")
print(df.describe())