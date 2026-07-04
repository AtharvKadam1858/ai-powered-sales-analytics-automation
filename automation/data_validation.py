import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

CLEANED_FILE = os.path.join(DATA_DIR, "cleaned_sales_data.csv")


def validate_data():
    df = pd.read_csv(CLEANED_FILE)

    validation_results = {
        "total_records": len(df),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_records": int(df.duplicated().sum()),
        "negative_revenue_records": int((df["revenue"] < 0).sum()),
        "negative_profit_records": int((df["profit"] < 0).sum()),
        "invalid_quantity_records": int((df["quantity"] <= 0).sum()),
    }

    total_checks = 6
    failed_checks = sum(1 for value in validation_results.values() if value != 0)
    failed_checks -= 1 if validation_results["total_records"] != 0 else 0

    data_quality_score = round(((total_checks - failed_checks) / total_checks) * 100, 2)
    validation_results["data_quality_score"] = data_quality_score

    return validation_results


if __name__ == "__main__":
    results = validate_data()
    print("Data validation completed successfully.")
    print(results)