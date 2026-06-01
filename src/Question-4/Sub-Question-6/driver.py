from util import get_spark, read_json_file
import re

spark = get_spark("Question4_6")

df = read_json_file(
    spark,
    "employee.json"
)

def camel_to_snake(column_name):

    return re.sub(
        r'(?<!^)(?=[A-Z])',
        '_',
        column_name
    ).lower()

for col_name in df.columns:

    df = df.withColumnRenamed(
        col_name,
        camel_to_snake(col_name)
    )

df.printSchema()
df.show(truncate=False)