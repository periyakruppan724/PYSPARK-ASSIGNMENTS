from util import *

spark = get_spark("Question5_5")

employee_df = get_employee_df(spark)

employee_df.select(
    "employee_id",
    "employee_name",
    "salary",
    "state",
    "age",
    "department"
).show()