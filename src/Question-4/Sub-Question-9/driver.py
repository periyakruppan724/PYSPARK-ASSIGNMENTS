from util import get_spark, read_json_file
from pyspark.sql.functions import (
    current_date,
    year,
    month,
    dayofmonth
)

spark = get_spark("Question4_9")

spark.sql(
    "CREATE DATABASE IF NOT EXISTS employee"
)

df = read_json_file(
    spark,
    "employee.json"
)

df = df.withColumn(
    "load_date",
    current_date()
)

df = df.withColumn(
    "year",
    year("load_date")
).withColumn(
    "month",
    month("load_date")
).withColumn(
    "day",
    dayofmonth("load_date")
)

df.write \
    .format("json") \
    .mode("overwrite") \
    .option(
        "replaceWhere",
        "year=2026 AND month=5 AND day=31"
    ) \
    .partitionBy(
        "year",
        "month",
        "day"
    ) \
    .saveAsTable(
        "employee.employee_details"
    )

print(
    "Table employee.employee_details created successfully"
)