from util import *

spark = get_spark("Question5_9")

spark.sql(
    "CREATE DATABASE IF NOT EXISTS employee"
)

spark.sql("""
CREATE EXTERNAL TABLE employee.employee_parquet(
employee_id INT,
employee_name STRING,
department STRING,
country_name STRING,
salary INT,
age INT
)
STORED AS PARQUET
LOCATION '/user/hive/warehouse/employee_parquet'
""")

spark.sql("""
CREATE EXTERNAL TABLE employee.employee_csv(
employee_id INT,
employee_name STRING,
department STRING,
country_name STRING,
salary INT,
age INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
LOCATION '/user/hive/warehouse/employee_csv'
""")