from util import get_spark, read_json_file

spark = get_spark("Question4_1")

df = read_json_file(
    spark,
    "employee.json"
)

df.printSchema()
df.show(truncate=False)