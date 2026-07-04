import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

RAW_FILE = os.path.join(DATA_DIR, "raw_sales_data.csv")
CLEANED_FILE = os.path.join(DATA_DIR, "cleaned_sales_data.csv")


def clean_data():
    df = pd.read_csv(RAW_FILE)

    initial_rows = len(df)

    df = df.drop_duplicates()

    df["customer_city"] = df["customer_city"].fillna("Unknown")
    df["payment_method"] = df["payment_method"].fillna("Unknown")
    df["profit"] = df["profit"].fillna(0)

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date"])

    numeric_columns = [
        "quantity",
        "unit_price",
        "discount_percent",
        "revenue",
        "cost",
        "profit"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    df = df[df["quantity"] > 0]
    df = df[df["revenue"] >= 0]

    df.to_csv(CLEANED_FILE, index=False)

    cleaning_summary = {
        "initial_rows": initial_rows,
        "final_rows": len(df),
        "duplicates_removed": initial_rows - len(df),
        "missing_values_after_cleaning": int(df.isnull().sum().sum())
    }

    return df, cleaning_summary


if __name__ == "__main__":
    cleaned_df, summary = clean_data()
    print("Data cleaning completed successfully.")
    print(summary)