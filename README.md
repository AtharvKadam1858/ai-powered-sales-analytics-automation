# AI-Powered Sales Analytics Automation & Business Reporting System

An end-to-end analytics automation system that automatically generates a sales dataset, cleans data, validates data quality, calculates KPIs, generates business insights, creates charts, prepares Excel and PDF reports, and displays everything in an interactive Streamlit dashboard.

## Project Overview

This project demonstrates a complete analytics automation workflow using Python. It reduces manual reporting work by automating repetitive data analysis and business reporting tasks.

## Key Features

• Automated raw sales data generation  
• Automated data cleaning and duplicate removal  
• Missing value handling  
• Data quality validation  
• KPI calculation  
• Business insight generation  
• Automated chart generation  
• Excel analytics report generation  
• PDF business report generation  
• Email-ready summary generation  
• Interactive Streamlit dashboard  
• Downloadable reports and cleaned dataset  

## Technologies Used

• Python  
• Pandas  
• NumPy  
• Streamlit  
• Plotly  
• Matplotlib  
• OpenPyXL  
• ReportLab  
• Faker  

## Automation Workflow

Raw CSV Data  
→ Data Cleaning  
→ Data Validation  
→ KPI Calculation  
→ Business Insights  
→ Chart Generation  
→ Excel Report  
→ PDF Report  
→ Streamlit Dashboard  

## How to Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python automation\workflow_runner.py
streamlit run app.py