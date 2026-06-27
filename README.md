# 🏥 Healthcare ETL Data Pipeline

## Project Overview
An end-to-end ETL pipeline built using Python and SQL that processes 
real hospital patient data, loads it into a Star Schema in SQLite, 
and generates business insights through analytics queries and charts.

## Tech Stack
- Python (Pandas, SQLAlchemy, Matplotlib, Seaborn)
- SQLite (Data Warehouse)
- SQL (Analytics Queries)
- Git & GitHub

## Pipeline Architecture
Raw CSV → Extract → Transform → Load (Star Schema) → Analytics & Charts

## Star Schema Design
- fact_admissions  → main fact table
- dim_patient      → patient details
- dim_disease      → disease categories
- dim_doctor       → doctor and hospital
- dim_date         → date breakdown (month, year, quarter)

## Key Insights Found
- Obesity has the highest average billing amount ($25,804)
- Admissions peaked in 2020 with 11,172 cases
- Asthma patients have the longest average stay (15.7 days)
- Test results evenly split across Normal, Abnormal, Inconclusive

## Data Cleaning Steps
- Removed 534 duplicate records
- Standardized name and text column formatting
- Converted date columns to datetime format
- Added derived column: length_of_stay

## How to Run
1. Clone the repo
2. Install dependencies:
pip install pandas matplotlib seaborn sqlalchemy
3. Run scripts in order:
python scripts/01_extract.py
python scripts/02_transform.py
python scripts/03_load.py
python scripts/04_analytics.py

## Dashboard Preview
![Dashboard](output/charts/healthcare_dashboard.png)