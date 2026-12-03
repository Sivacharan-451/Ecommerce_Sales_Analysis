
import pandas as pd
import numpy as np

# Load the dataset
file_path = "data/raw/ecommerce_sales_1000_records.csv"
df = pd.read_csv(file_path)

print("\n--- Dataset Information ---")
print("Dataset loaded successfully!")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Display basic information
print("\n--- Column Names ---")
print(df.columns.tolist())

print("\n--- First 5 Records ---")
print(df.head())

print("\n--- Data Types ---")
print(df.dtypes)

# Check data quality
print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Duplicate Records ---")
print("Total duplicates:", df.duplicated().sum())

# Statistical summary
print("\n--- Statistical Summary ---")
print(df.describe())

# Convert invoice date into datetime format
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("\n--- Invoice Date Range ---")
print("Start Date:", df["InvoiceDate"].min())
print("End Date:", df["InvoiceDate"].max())

# Check invalid quantities and prices
print("\n--- Data Validation ---")

negative_quantity = df[df["Quantity"] < 0]
invalid_prices = df[df["UnitPrice"] <= 0]

print("Negative quantity records:", len(negative_quantity))
print("Invalid price records:", len(invalid_prices))

# Customer analysis
print("\n--- Customer Analysis ---")
print("Unique customers:", df["CustomerID"].nunique())
print("Missing customer IDs:", df["CustomerID"].isnull().sum())

# Product analysis
print("\n--- Product Analysis ---")
print("Unique products:", df["StockCode"].nunique())

# Country analysis
print("\n--- Country Analysis ---")
print("Unique countries:", df["Country"].nunique())

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\n--- Preliminary Revenue ---")
print("Total revenue:", round(df["Revenue"].sum(), 2))

# Find top 5 products by quantity sold
print("\n--- Top 5 Products by Quantity ---")

top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_products)

# Find top 5 countries by revenue
print("\n--- Top 5 Countries by Revenue ---")

top_countries = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_countries)

print("\n--- Data Exploration Completed ---")
