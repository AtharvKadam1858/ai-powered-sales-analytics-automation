import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

CLEANED_FILE = os.path.join(DATA_DIR, "cleaned_sales_data.csv")
EXCEL_REPORT = os.path.join(REPORTS_DIR, "sales_analytics_report.xlsx")

os.makedirs(REPORTS_DIR, exist_ok=True)


def generate_excel_report():
    df = pd.read_csv(CLEANED_FILE)
    delivered_df = df[df["order_status"] == "Delivered"].copy()

    category_summary = delivered_df.groupby("category", as_index=False).agg({
        "revenue": "sum",
        "profit": "sum",
        "quantity": "sum"
    })

    region_summary = delivered_df.groupby("region", as_index=False).agg({
        "revenue": "sum",
        "profit": "sum",
        "quantity": "sum"
    })

    product_summary = delivered_df.groupby("product_name", as_index=False).agg({
        "revenue": "sum",
        "profit": "sum",
        "quantity": "sum"
    }).sort_values("revenue", ascending=False)

    with pd.ExcelWriter(EXCEL_REPORT, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Cleaned Data", index=False)
        category_summary.to_excel(writer, sheet_name="Category Summary", index=False)
        region_summary.to_excel(writer, sheet_name="Region Summary", index=False)
        product_summary.to_excel(writer, sheet_name="Product Summary", index=False)

    return EXCEL_REPORT


if __name__ == "__main__":
    report_path = generate_excel_report()
    print("Excel report generated successfully.")
    print(report_path)