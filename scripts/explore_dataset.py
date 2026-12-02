
import pandas as pd
import numpy as np

# -----------------------------------
# 1. Load Dataset
# -----------------------------------

file_path = "data/raw/ecommerce_sales_1000_records.csv"

df = pd.read_csv(file_path)

print("\n========== DATASET LOADED ==========")
print("Dataset loaded successfully!")


# -----------------------------------
# 2. Dataset Shape
# -----------------------------------

print("\n========== DATASET SHAPE ==========")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])


# -----------------------------------
# 3. Column Names
# -----------------------------------

print("\n========== COLUMN NAMES ==========")

print(df.columns.tolist())


# -----------------------------------
# 4. First 5 Records
# -----------------------------------

print("\n========== FIRST 5 RECORDS ==========")

print(df.head())


# -----------------------------------
# 5. Data Types
# -----------------------------------

print("\n========== DATA TYPES ==========")

print(df.dtypes)


# -----------------------------------
# 6. Missing Values
# -----------------------------------

print("\n========== MISSING VALUES ==========")

print(df.isnull().sum())


# -----------------------------------
# 7. Duplicate Records
# -----------------------------------

print("\n========== DUPLICATE RECORDS ==========")

print("Total Duplicates:", df.duplicated().sum())


# -----------------------------------
# 8. Statistical Summary
# -----------------------------------

print("\n========== STATISTICAL SUMMARY ==========")

print(df.describe())


# -----------------------------------
# 9. Date Range
# -----------------------------------

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("\n========== DATE RANGE ==========")

print("Start Date:", df["InvoiceDate"].min())
print("End Date:", df["InvoiceDate"].max())


# -----------------------------------
# 10. Negative Quantities
# -----------------------------------

print("\n========== NEGATIVE QUANTITIES ==========")

negative_quantity = df[df["Quantity"] < 0]

print("Negative Quantity Records:", len(negative_quantity))


# -----------------------------------
# 11. Zero or Negative Prices
# -----------------------------------

print("\n========== INVALID PRICES ==========")

invalid_prices = df[df["UnitPrice"] <= 0]

print("Invalid Price Records:", len(invalid_prices))


# -----------------------------------
# 12. Unique Customers
# -----------------------------------

print("\n========== CUSTOMER ANALYSIS ==========")

print("Unique Customers:", df["CustomerID"].nunique())

print("Missing Customer IDs:", df["CustomerID"].isnull().sum())


# -----------------------------------
# 13. Unique Products
# -----------------------------------

print("\n========== PRODUCT ANALYSIS ==========")

print("Unique Products:", df["StockCode"].nunique())


# -----------------------------------
# 14. Unique Countries
# -----------------------------------

print("\n========== COUNTRY ANALYSIS ==========")

print("Unique Countries:", df["Country"].nunique())


# -----------------------------------
# 15. Preliminary Revenue
# -----------------------------------

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\n========== PRELIMINARY REVENUE ==========")

print("Total Revenue:", round(df["Revenue"].sum(), 2))


# -----------------------------------
# 16. Top 5 Products by Quantity
# -----------------------------------

print("\n========== TOP 5 PRODUCTS ==========")

top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_products)


# -----------------------------------
# 17. Top 5 Countries by Revenue
# -----------------------------------

print("\n========== TOP 5 COUNTRIES ==========")

top_countries = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_countries)


# -----------------------------------
# 18. Exploration Completed
# -----------------------------------

print("\n========== EXPLORATION COMPLETED ==========")
