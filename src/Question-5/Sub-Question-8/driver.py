from util import *
from pyspark.sql.functions import current_date

spark = get_spark("Question5_8")

employee_df = get_employee_df(spark)
country_df = get_country_df(spark)

df = employee_df.join(
    country_df,
    employee_df.state == country_df.country_code,
    "left"
).select(
    "employee_id",
    "employee_name",
    "department",
    "country_name",
    "salary",
    "age"
)

for col_name in df.columns:
    df = df.withColumnRenamed(
        col_name,
        col_name.lower()
    )

df = df.withColumn(
    "load_date",
    current_date()
)

df.show()