# E2E-Retail-Sales-Performance-Analysis
End-to-end data pipeline and dashboard built using Snowflake, Snowpark, and Streamlit.

## Overview
This project analyzes retail sales data to generate insights on product performance, regional trends, and revenue patterns.

The pipeline follows a modern data engineering architecture:
- Data ingestion and storage in Snowflake
- Transformation using Snowpark (Python)
- Visualization using Streamlit in Snowflake
  
## Tech Stack
- Snowflake (Data Warehouse)
- Snowpark (Data Transformation)
- Streamlit in Snowflake (Dashboard)
- Python (Data Processing)

## Data Pipeline
1. Load raw data into Snowflake (`SALES_RAW`)
2. Create derived columns:
   - YEAR
   - MONTH
   - TOTAL_REVENUE
3. Generate aggregated metrics:
   - Product Sales Leaderboard
   - Regional Sales Comparison
   - Monthly Sales Trends
   - Units Sold vs Revenue
   - Average Order Value (AOV)
4. Store results as Snowflake tables
5. Visualize results using Streamlit

## Key Metrics
- Total Revenue by Product
- Revenue by Region
- Monthly Revenue Trends
- Units Sold vs Revenue
- Average Order Value (AOV)


## How to Run (Snowflake)
1. Upload data to Snowflake table:
   `MYDB.PUBLIC.SALES_RAW`

2. Run Snowpark pipeline:
   - Use Snowflake Python Worksheet
   - Execute `snowpark_pipeline.py`

3. Run Streamlit app:
   - Deploy in Snowflake
   - Select `app.py`

## Notes
- All transformations are executed inside Snowflake using Snowpark
- No external BI tools used
- Dashboard is fully integrated within Snowflake

## Author
JEF_007

