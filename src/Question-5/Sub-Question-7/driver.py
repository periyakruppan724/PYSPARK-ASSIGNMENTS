from util import *

spark = get_spark("Question5_7")

employee_df = get_employee_df(spark)
country_df = get_country_df(spark)

result = employee_df.join(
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

result.show()