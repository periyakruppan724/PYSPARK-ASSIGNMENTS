from util import get_spark, read_json_file
from pyspark.sql.functions import (
    current_date,
    year,
    month,
    dayofmonth
)

spark = get_spark("Question4_8")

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
)

df = df.withColumn(
    "month",
    month("load_date")
)

df = df.withColumn(
    "day",
    dayofmonth("load_date")
)

df.show(truncate=False)