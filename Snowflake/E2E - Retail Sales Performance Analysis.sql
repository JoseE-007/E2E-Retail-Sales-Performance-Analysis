
USE DATABASE MYDB;
USE ROLE ACCOUNTADMIN;
USE WAREHOUSE COMPUTE_WH;
USE SCHEMA MYDB.PUBLIC;

-- project2-retail-sales-performance-analysis (Bucket)
-- project2-retail-sales-performance-analysis (role) 

--Create an storage integration with s3 bucket and iam role

CREATE OR REPLACE STORAGE INTEGRATION P2_S3_INT
TYPE = EXTERNAL_STAGE
STORAGE_PROVIDER = 'S3'
ENABLED = TRUE
STORAGE_AWS_ROLE_ARN = 'arn:aws:iam::193869481382:role/project2-retail-sales-performance-analysis-role'
STORAGE_ALLOWED_LOCATIONS = ('s3://project2-retail-sales-performance-analysis/raw_data/');


--Describe the Storage integration
DESC INTEGRATION P2_S3_INT;

--Create a CSV File Format
CREATE OR REPLACE FILE FORMAT MY_CSV_FORMAT
TYPE = 'CSV'
FIELD_DELIMITER = ','
RECORD_DELIMITER = '\n'
SKIP_HEADER = 1;

--Create an external s3 stage
CREATE OR REPLACE STAGE MY_S3_STAGE
STORAGE_INTEGRATION = P2_S3_INT
URL = 's3://project2-retail-sales-performance-analysis/raw_data/'
FILE_FORMAT = MY_CSV_FORMAT;

--Access the s3 external stage
LIST @MY_S3_STAGE;

-- 4. Create raw table


CREATE OR REPLACE TABLE MYDB.PUBLIC.SALES_RAW (
    date DATE,
    product STRING,
    region STRING,
    units_sold NUMBER,
    unit_price FLOAT,
    sales FLOAT
);

-- Check what's going on.
DESC TABLE MYDB.PUBLIC.SALES_RAW;

--Load data into the table from s3 bucket
COPY INTO SALES_RAW
FROM @MY_S3_STAGE
FILE_FORMAT = (FORMAT_NAME = MY_CSV_FORMAT);

SELECT * FROM MYDB.PUBLIC.METRIC_PRODUCT_SALES;
SELECT * FROM MYDB.PUBLIC.METRIC_REGIONAL_SALES;
SELECT * FROM MYDB.PUBLIC.METRIC_MONTHLY_SALES;
SELECT * FROM MYDB.PUBLIC.METRIC_UNITS_VS_REVENUE;
SELECT * FROM MYDB.PUBLIC.METRIC_AOV_OVERALL;



