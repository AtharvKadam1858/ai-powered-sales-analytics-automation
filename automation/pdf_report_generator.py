import os
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")

CLEANED_FILE = os.path.join(DATA_DIR, "cleaned_sales_data.csv")
PDF_REPORT = os.path.join(REPORTS_DIR, "sales_business_report.pdf")

os.makedirs(REPORTS_DIR, exist_ok=True)


def generate_pdf_report():
    df = pd.read_csv(CLEANED_FILE)
    delivered_df = df[df["order_status"] == "Delivered"]

    total_revenue = delivered_df["revenue"].sum()
    total_profit = delivered_df["profit"].sum()
    total_orders = delivered_df["order_id"].nunique()
    profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0

    c = canvas.Canvas(PDF_REPORT, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, height - 50, "Sales Business Analytics Report")

    c.setFont("Helvetica", 11)
    c.drawString(50, height - 90, f"Total Revenue: Rs. {total_revenue:,.2f}")
    c.drawString(50, height - 115, f"Total Profit: Rs. {total_profit:,.2f}")
    c.drawString(50, height - 140, f"Total Orders: {total_orders}")
    c.drawString(50, height - 165, f"Profit Margin: {profit_margin:.2f}%")

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 210, "Generated Charts")

    charts = [
        "monthly_sales.png",
        "category_performance.png",
        "regional_sales.png",
        "profit_analysis.png"
    ]

    y = height - 450
    for chart in charts[:2]:
        chart_path = os.path.join(CHARTS_DIR, chart)
        if os.path.exists(chart_path):
            c.drawImage(chart_path, 50, y, width=500, height=200)
            y -= 230

    c.showPage()

    y = height - 250
    for chart in charts[2:]:
        chart_path = os.path.join(CHARTS_DIR, chart)
        if os.path.exists(chart_path):
            c.drawImage(chart_path, 50, y, width=500, height=200)
            y -= 230

    c.save()
    return PDF_REPORT


if __name__ == "__main__":
    report_path = generate_pdf_report()
    print("PDF report generated successfully.")
    print(report_path)