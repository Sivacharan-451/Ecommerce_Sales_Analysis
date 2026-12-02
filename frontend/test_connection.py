
from db_connection import test_connection


try:
    total_records = test_connection()

    print("MySQL connection successful!")
    print("Database: ecommerce_analysis")
    print("Table: ecommerce_sales")
    print("Total records:", total_records)

except Exception as error:
    print("MySQL connection failed.")
    print("Error:", error)
