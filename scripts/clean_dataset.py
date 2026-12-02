
import pandas as pd
from pathlib import Path

# ==========================================
# 1. Define File Paths
# ==========================================

project_root = Path(__file__).resolve().parent.parent

input_file = project_root / "data" / "raw" / "ecommerce_sales_1000_records.csv"

output_file = project_root / "data" / "processed" / "ecommerce_sales_cleaned.csv"


# ==========================================
# 2. Load Dataset
# ==========================================

df = pd.read_csv(input_file)

print("Raw Dataset Loaded")
print("Original Records:", len(df))


# ==========================================
# 3. Standardize Column Names
# ==========================================

df.columns = df.columns.str.strip()

df.columns = df.columns.str.replace(" ", "_")

print("\nColumn Names Standardized")


# ==========================================
# 4. Remove Duplicate Records
# ==========================================

duplicates = df.duplicated().sum()

print("\nDuplicate Records:", duplicates)

df = df.drop_duplicates()

print("Records After Removing Duplicates:", len(df))


# ==========================================
# 5. Handle Missing Values
# ==========================================

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Remove records without essential transaction details
df = df.dropna(
    subset=[
        "InvoiceNo",
        "StockCode",
        "Description",
        "InvoiceDate",
        "Quantity",
        "UnitPrice",
        "Country"
    ]
)

# CustomerID is allowed to be missing
df["CustomerID"] = df["CustomerID"].fillna("Unknown")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# ==========================================
# 6. Convert Data Types
# ==========================================

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"],
    errors="coerce"
)

# Remove records with invalid conversions
df = df.dropna(
    subset=["InvoiceDate", "Quantity", "UnitPrice"]
)

df["Quantity"] = df["Quantity"].astype(int)


# ==========================================
# 7. Remove Invalid Transactions
# ==========================================

# Remove zero quantity transactions
df = df[df["Quantity"] != 0]

# Remove zero or negative prices
df = df[df["UnitPrice"] > 0]

print("\nInvalid Transactions Removed")


# ==========================================
# 8. Identify Returns and Cancellations
# ==========================================

df["InvoiceNo"] = df["InvoiceNo"].astype(str)

df["TransactionType"] = "Sale"

# Negative quantities represent returns or cancellations
df.loc[
    df["Quantity"] < 0,
    "TransactionType"
] = "Return/Cancellation"

# Invoice numbers beginning with C indicate cancellations
df.loc[
    df["InvoiceNo"].str.startswith("C"),
    "TransactionType"
] = "Cancellation"


# ==========================================
# 9. Calculate Revenue
# ==========================================

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df["Revenue"] = df["Revenue"].round(2)


# ==========================================
# 10. Clean Text Columns
# ==========================================

df["Description"] = (
    df["Description"]
    .astype(str)
    .str.strip()
    .str.upper()
)

df["Country"] = (
    df["Country"]
    .astype(str)
    .str.strip()
)

df["StockCode"] = (
    df["StockCode"]
    .astype(str)
    .str.strip()
)

df["CustomerID"] = (
    df["CustomerID"]
    .astype(str)
    .str.strip()
)


# ==========================================
# 11. Add Year and Month Columns
# ==========================================

df["Year"] = df["InvoiceDate"].dt.year

df["Month"] = df["InvoiceDate"].dt.month

df["MonthName"] = df["InvoiceDate"].dt.strftime("%B")

df["YearMonth"] = df["InvoiceDate"].dt.strftime("%Y-%m")


# ==========================================
# 12. Sort Dataset
# ==========================================

df = df.sort_values(
    by="InvoiceDate"
).reset_index(drop=True)


# ==========================================
# 13. Create Output Folder
# ==========================================

output_file.parent.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================
# 14. Save Cleaned Dataset
# ==========================================

df.to_csv(
    output_file,
    index=False
)


# ==========================================
# 15. Final Verification
# ==========================================

print("\n========== CLEANING COMPLETED ==========")

print("Original Records:", 1000)

print("Cleaned Records:", len(df))

print("Total Columns:", len(df.columns))

print("Missing Values:")
print(df.isnull().sum())

print("\nTransaction Types:")
print(df["TransactionType"].value_counts())

print("\nTotal Revenue:", round(df["Revenue"].sum(), 2))

print("\nCleaned Dataset Saved At:")
print(output_file)
