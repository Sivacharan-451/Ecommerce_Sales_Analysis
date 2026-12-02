
from data_loader import load_sales_data


def main():
    try:
        df = load_sales_data()

        print("Data loaded successfully!")
        print("Total records:", len(df))

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nFirst 5 records:")
        print(df.head())

    except Exception as error:
        print("Data loading failed.")
        print(error)


if __name__ == "__main__":
    main()
