from util import get_spark, read_json_file
from pyspark.sql.functions import explode

spark = get_spark("Question4_3")

df = read_json_file(
    spark,
    "employee.json"
)

original_count = df.count()

flatten_df = df.select(
    "id",
    explode("employee.skills").alias("skill")
)

flatten_count = flatten_df.count()

print(
    "Original Count :",
    original_count
)

print(
    "Flatten Count :",
    flatten_count
)