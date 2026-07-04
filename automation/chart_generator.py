import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")

CLEANED_FILE = os.path.join(DATA_DIR, "cleaned_sales_data.csv")

os.makedirs(CHARTS_DIR, exist_ok=True)


def generate_charts():
    df = pd.read_csv(CLEANED_FILE)
    delivered_df = df[df["order_status"] == "Delivered"].copy()
    delivered_df["order_date"] = pd.to_datetime(delivered_df["order_date"])
    delivered_df["month"] = delivered_df["order_date"].dt.to_period("M").astype(str)

    monthly_sales = delivered_df.groupby("month")["revenue"].sum()
    monthly_sales.plot(kind="line", marker="o", figsize=(10, 5), title="Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "monthly_sales.png"))
    plt.close()

    category_sales = delivered_df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    category_sales.plot(kind="bar", figsize=(10, 5), title="Category Performance")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "category_performance.png"))
    plt.close()

    regional_sales = delivered_df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    regional_sales.plot(kind="bar", figsize=(10, 5), title="Regional Sales")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "regional_sales.png"))
    plt.close()

    profit_analysis = delivered_df.groupby("category")["profit"].sum().sort_values(ascending=False)
    profit_analysis.plot(kind="bar", figsize=(10, 5), title="Profit Analysis by Category")
    plt.xlabel("Category")
    plt.ylabel("Profit")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "profit_analysis.png"))
    plt.close()

    return [
        "monthly_sales.png",
        "category_performance.png",
        "regional_sales.png",
        "profit_analysis.png"
    ]


if __name__ == "__main__":
    charts = generate_charts()
    print("Charts generated successfully.")
    print(charts)