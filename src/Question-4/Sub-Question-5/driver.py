from util import get_spark, read_json_file

spark = get_spark("Question4_5")

df = read_json_file(
    spark,
    "employee.json"
)

filtered_df = df.filter(
    df.id == "0001"
)

filtered_df.show(truncate=False)