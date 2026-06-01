from util import get_spark, read_json_file
from pyspark.sql.functions import current_date

spark = get_spark("Question4_7")

df = read_json_file(
    spark,
    "employee.json"
)

result_df = df.withColumn(
    "load_date",
    current_date()
)

result_df.show(truncate=False)