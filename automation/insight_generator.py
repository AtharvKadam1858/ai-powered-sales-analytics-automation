import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

CLEANED_FILE = os.path.join(DATA_DIR, "cleaned_sales_data.csv")
INSIGHTS_FILE = os.path.join(REPORTS_DIR, "business_insights.txt")
EMAIL_SUMMARY_FILE = os.path.join(REPORTS_DIR, "email_summary.txt")

os.makedirs(REPORTS_DIR, exist_ok=True)


def generate_insights():
    df = pd.read_csv(CLEANED_FILE)
    delivered_df = df[df["order_status"] == "Delivered"]

    top_category = (
        delivered_df.groupby("category")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(1)
    )

    top_region = (
        delivered_df.groupby("region")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(1)
    )

    top_product = (
        delivered_df.groupby("product_name")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(1)
    )

    payment_method = (
        delivered_df.groupby("payment_method")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(1)
    )

    total_revenue = delivered_df["revenue"].sum()
    total_profit = delivered_df["profit"].sum()
    profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0

    insights = [
        f"Top revenue category is {top_category.index[0]} with revenue of ₹{top_category.iloc[0]:,.2f}.",
        f"Top revenue region is {top_region.index[0]} with revenue of ₹{top_region.iloc[0]:,.2f}.",
        f"Best-performing product is {top_product.index[0]} with revenue of ₹{top_product.iloc[0]:,.2f}.",
        f"Highest revenue payment method is {payment_method.index[0]} with revenue of ₹{payment_method.iloc[0]:,.2f}.",
        f"Overall profit margin is {profit_margin:.2f}%."
    ]

    with open(INSIGHTS_FILE, "w", encoding="utf-8") as file:
        file.write("Business Insights Report\n")
        file.write("=" * 40 + "\n\n")
        for insight in insights:
            file.write(f"- {insight}\n")

    email_summary = f"""
Hello Team,

The automated sales analytics workflow has been completed successfully.

Key Summary:
- Total Revenue: ₹{total_revenue:,.2f}
- Total Profit: ₹{total_profit:,.2f}
- Profit Margin: {profit_margin:.2f}%
- Top Category: {top_category.index[0]}
- Top Region: {top_region.index[0]}
- Best Product: {top_product.index[0]}

The cleaned dataset, Excel report, PDF report, charts, and business insights have been generated automatically.

Regards,
Analytics Automation System
"""

    with open(EMAIL_SUMMARY_FILE, "w", encoding="utf-8") as file:
        file.write(email_summary)

    return insights


if __name__ == "__main__":
    result = generate_insights()
    print("Business insights generated successfully.")
    for item in result:
        print(item)