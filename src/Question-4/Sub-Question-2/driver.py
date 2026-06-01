from util import get_spark, read_json_file
from pyspark.sql.functions import col

spark = get_spark("Question4_2")

df = read_json_file(
    spark,
    "employee.json"
)

flatten_df = df.select(
    col("id"),
    col("employee.name").alias("employee_name"),
    col("employee.city").alias("city"),
    col("employee.skills")
)

flatten_df.show(truncate=False)