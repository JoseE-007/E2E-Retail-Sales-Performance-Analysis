import streamlit as st
from snowflake.snowpark.context import get_active_session

# -----------------------------
# Page setup
# -----------------------------
st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")
st.title("Retail Sales Performance Dashboard")
st.write("Interactive dashboard built with Streamlit in Snowflake.")

# -----------------------------
# Get Snowflake session
# -----------------------------
session = get_active_session()

# -----------------------------
# Load data from Snowflake tables
# -----------------------------
product_sales = session.table("MYDB.PUBLIC.METRIC_PRODUCT_SALES").to_pandas()
regional_sales = session.table("MYDB.PUBLIC.METRIC_REGIONAL_SALES").to_pandas()
monthly_sales = session.table("MYDB.PUBLIC.METRIC_MONTHLY_SALES").to_pandas()
units_vs_revenue = session.table("MYDB.PUBLIC.METRIC_UNITS_VS_REVENUE").to_pandas()
aov_overall = session.table("MYDB.PUBLIC.METRIC_AOV_OVERALL").to_pandas()

# -----------------------------
# KPI section
# -----------------------------
st.subheader("Key Metric")

aov_value = aov_overall.iloc[0]["AOV"]
st.metric(label="Average Order Value (AOV)", value=f"${aov_value:,.2f}")

# -----------------------------
# Charts section
# -----------------------------
st.subheader("Product Sales Leaderboard")
st.bar_chart(product_sales.set_index("PRODUCT")["TOTAL_REVENUE"])

st.subheader("Regional Sales Comparison")
st.bar_chart(regional_sales.set_index("REGION")["TOTAL_REVENUE"])

st.subheader("Monthly Sales Trend")
monthly_sales["YEAR_MONTH"] = (
    monthly_sales["YEAR"].astype(str) + "-" + monthly_sales["MONTH"].astype(str).str.zfill(2)
)
st.line_chart(monthly_sales.set_index("YEAR_MONTH")["TOTAL_REVENUE"])

st.subheader("Units Sold vs Revenue")
st.dataframe(units_vs_revenue, use_container_width=True)