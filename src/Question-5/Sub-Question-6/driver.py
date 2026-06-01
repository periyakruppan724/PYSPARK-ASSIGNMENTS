from util import *

spark = get_spark("Question5_6")

employee_df = get_employee_df(spark)
department_df = get_department_df(spark)

print("INNER JOIN")

employee_df.join(
    department_df,
    employee_df.department == department_df.dept_id,
    "inner"
).show()

print("LEFT JOIN")

employee_df.join(
    department_df,
    employee_df.department == department_df.dept_id,
    "left"
).show()

print("RIGHT JOIN")

employee_df.join(
    department_df,
    employee_df.department == department_df.dept_id,
    "right"
).show()