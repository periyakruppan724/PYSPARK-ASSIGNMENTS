from util import *

spark = get_spark("Question5_3")

employee_df = get_employee_df(spark)
department_df = get_department_df(spark)

result = employee_df.join(
    department_df,
    employee_df.department == department_df.dept_id,
    "inner"
).filter(
    employee_df.employee_name.startswith("m")
).select(
    "employee_name",
    "dept_name"
)

result.show()