import snowflake.snowpark as snowpark
from snowflake.snowpark.functions import (
    col, sum as sf_sum, avg, month, year, round as sf_round
)

def main(session: snowpark.Session):
# ======================================
# Snowpark Pipeline - Retail Sales
# ======================================
# Extract → Transform → Load (ETL)
# - Source: SALES_RAW
# - Output: Aggregated metric tables
# ======================================

    # =========================
    # 1. Read raw table
    # =========================
    df = session.table("MYDB.PUBLIC.SALES_RAW")

    # =========================
    # 2. Create derived columns
    # =========================
    sales_df = (
        df.with_column("YEAR", year(col("DATE")))
          .with_column("MONTH", month(col("DATE")))
          .with_column("TOTAL_REVENUE", sf_round(col("UNITS_SOLD") * col("UNIT_PRICE"),2))
          .sort(col("TOTAL_REVENUE").desc())
        
     )
    print("Entire DataFrame sales_df:")
    sales_df.show()
    
    
  
    

    # =========================
    # 3. Metric 5.1 Product Sales Leaderboard
    # =========================
    product_sales = (
        sales_df.group_by("PRODUCT")
        .agg(
            sf_round(sf_sum("TOTAL_REVENUE"), 2).alias("TOTAL_REVENUE")
        )
        .sort(col("TOTAL_REVENUE").desc())
    )

    print("product_sales:")
    product_sales.show()
    
    

    # =========================
    # 4. Metric 5.2 Regional Sales Comparison
    # =========================
    regional_sales = (
        sales_df.group_by("REGION")
        .agg(
            sf_round(sf_sum("TOTAL_REVENUE"), 2).alias("TOTAL_REVENUE")
        )
        .sort(col("TOTAL_REVENUE").desc())
    )

    print("regional_sales:")
    regional_sales.show()
  
    

    # =========================
    # 5. Metric 5.3 Monthly Trend Analysis
    # =========================
    monthly_sales = (
        sales_df.group_by("YEAR", "MONTH")
        .agg(
            sf_round(sf_sum("TOTAL_REVENUE"), 2).alias("TOTAL_REVENUE")
        )
        .sort("YEAR", "MONTH")
    )
    print("monthly_sales:")
    monthly_sales.show()
    

    # =========================
    # 6. Metric 5.4 Units Sold vs Revenue
    # =========================
    units_vs_revenue = (
        sales_df.group_by("PRODUCT")
        .agg(
            sf_sum("UNITS_SOLD").alias("TOTAL_UNITS_SOLD"),
            sf_round(sf_sum("TOTAL_REVENUE"), 2).alias("TOTAL_REVENUE")
        )
        .sort(col("TOTAL_REVENUE").desc())
    )
    
    
    print("units_vs_revenue: ")
    units_vs_revenue.show()
    
    # =========================
    # 7. Metric 5.5 Average Order Value by region and product
    # =========================
    aov_overall = (
        sales_df.group_by("REGION","PRODUCT")
            .agg(
            sf_round(
                sf_sum("TOTAL_REVENUE") / sf_sum("UNITS_SOLD"), 2
            ).alias("AOV")
        )
        .sort(col("AOV").desc())
    )
   
    print("Average Order Value:")
    aov_overall.show()

    # The results to new tables for the Streamlit Dashboard
    sales_df.write.mode("overwrite").save_as_table("MYDB.PUBLIC.SALES_TRANSFORMED")
    product_sales.write.mode("overwrite").save_as_table("MYDB.PUBLIC.METRIC_PRODUCT_SALES")
    regional_sales.write.mode("overwrite").save_as_table("MYDB.PUBLIC.METRIC_REGIONAL_SALES")
    monthly_sales.write.mode("overwrite").save_as_table("MYDB.PUBLIC.METRIC_MONTHLY_SALES")
    units_vs_revenue.write.mode("overwrite").save_as_table("MYDB.PUBLIC.METRIC_UNITS_VS_REVENUE")
    aov_overall.write.mode("overwrite").save_as_table("MYDB.PUBLIC.METRIC_AOV_OVERALL")

   
