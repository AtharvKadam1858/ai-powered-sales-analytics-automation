import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

CLEANED_FILE = os.path.join(DATA_DIR, "cleaned_sales_data.csv")


def calculate_kpis():
    df = pd.read_csv(CLEANED_FILE)

    delivered_df = df[df["order_status"] == "Delivered"]

    total_revenue = delivered_df["revenue"].sum()
    total_profit = delivered_df["profit"].sum()
    total_orders = delivered_df["order_id"].nunique()
    total_customers = delivered_df["customer_name"].nunique()
    total_quantity = delivered_df["quantity"].sum()

    profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0
    average_order_value = total_revenue / total_orders if total_orders else 0

    kpis = {
        "total_revenue": round(total_revenue, 2),
        "total_profit": round(total_profit, 2),
        "total_orders": int(total_orders),
        "total_customers": int(total_customers),
        "total_quantity": int(total_quantity),
        "profit_margin": round(profit_margin, 2),
        "average_order_value": round(average_order_value, 2),
    }

    return kpis


if __name__ == "__main__":
    result = calculate_kpis()
    print("KPI calculation completed successfully.")
    print(result)