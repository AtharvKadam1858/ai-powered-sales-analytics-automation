import os

import pandas as pd
import plotly.express as px
import streamlit as st

from automation.workflow_runner import steps

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")

CLEANED_FILE = os.path.join(DATA_DIR, "cleaned_sales_data.csv")

st.set_page_config(
    page_title="Analytics Automation Mastery",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ AI-Powered Sales Analytics Automation & Business Reporting System")
st.caption("Automated workflow for data cleaning, validation, KPI calculation, insights, charts, Excel report, PDF report, and dashboard reporting.")

if st.button("▶ Run Full Automation Workflow"):
    import subprocess
    import sys

    with st.spinner("Running complete automation workflow..."):
        subprocess.run([sys.executable, "automation/workflow_runner.py"], check=True)

    st.success("Automation workflow completed successfully.")

if not os.path.exists(CLEANED_FILE):
    st.warning("Cleaned dataset not found. Click 'Run Full Automation Workflow' first.")
    st.stop()

df = pd.read_csv(CLEANED_FILE)
delivered_df = df[df["order_status"] == "Delivered"].copy()
delivered_df["order_date"] = pd.to_datetime(delivered_df["order_date"])
delivered_df["month"] = delivered_df["order_date"].dt.to_period("M").astype(str)

st.sidebar.header("Filters")

region_filter = st.sidebar.multiselect(
    "Select Region",
    sorted(delivered_df["region"].unique()),
    default=sorted(delivered_df["region"].unique())
)

category_filter = st.sidebar.multiselect(
    "Select Category",
    sorted(delivered_df["category"].unique()),
    default=sorted(delivered_df["category"].unique())
)

filtered_df = delivered_df[
    (delivered_df["region"].isin(region_filter)) &
    (delivered_df["category"].isin(category_filter))
]

total_revenue = filtered_df["revenue"].sum()
total_profit = filtered_df["profit"].sum()
total_orders = filtered_df["order_id"].nunique()
total_customers = filtered_df["customer_name"].nunique()
profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Orders", f"{total_orders:,}")
col4.metric("Customers", f"{total_customers:,}")
col5.metric("Profit Margin", f"{profit_margin:.2f}%")

st.divider()

col6, col7 = st.columns(2)

monthly_sales = filtered_df.groupby("month", as_index=False)["revenue"].sum()
fig1 = px.line(
    monthly_sales,
    x="month",
    y="revenue",
    markers=True,
    title="Monthly Sales Trend"
)
col6.plotly_chart(fig1, use_container_width=True)

category_sales = filtered_df.groupby("category", as_index=False)[["revenue", "profit"]].sum()
fig2 = px.bar(
    category_sales,
    x="category",
    y=["revenue", "profit"],
    barmode="group",
    title="Category Revenue vs Profit"
)
col7.plotly_chart(fig2, use_container_width=True)

col8, col9 = st.columns(2)

region_sales = filtered_df.groupby("region", as_index=False)["revenue"].sum()
fig3 = px.pie(
    region_sales,
    names="region",
    values="revenue",
    title="Regional Sales Distribution"
)
col8.plotly_chart(fig3, use_container_width=True)

payment_sales = filtered_df.groupby("payment_method", as_index=False)["revenue"].sum()
fig4 = px.bar(
    payment_sales,
    x="payment_method",
    y="revenue",
    title="Payment Method Revenue"
)
col9.plotly_chart(fig4, use_container_width=True)

st.divider()

st.subheader("📌 Automated Business Insights")

insight_file = os.path.join(REPORTS_DIR, "business_insights.txt")
if os.path.exists(insight_file):
    with open(insight_file, "r", encoding="utf-8") as file:
        st.text(file.read())

st.subheader("📊 Generated Reports")

excel_report = os.path.join(REPORTS_DIR, "sales_analytics_report.xlsx")
pdf_report = os.path.join(REPORTS_DIR, "sales_business_report.pdf")
email_summary = os.path.join(REPORTS_DIR, "email_summary.txt")

col10, col11, col12 = st.columns(3)

if os.path.exists(excel_report):
    with open(excel_report, "rb") as file:
        col10.download_button(
            "⬇ Download Excel Report",
            file,
            file_name="sales_analytics_report.xlsx"
        )

if os.path.exists(pdf_report):
    with open(pdf_report, "rb") as file:
        col11.download_button(
            "⬇ Download PDF Report",
            file,
            file_name="sales_business_report.pdf"
        )

if os.path.exists(email_summary):
    with open(email_summary, "rb") as file:
        col12.download_button(
            "⬇ Download Email Summary",
            file,
            file_name="email_summary.txt"
        )

st.subheader("🧾 Cleaned Sales Data")
st.dataframe(filtered_df.head(500), use_container_width=True)

st.download_button(
    label="⬇ Download Cleaned Dataset",
    data=filtered_df.to_csv(index=False),
    file_name="cleaned_sales_data.csv",
    mime="text/csv"
)