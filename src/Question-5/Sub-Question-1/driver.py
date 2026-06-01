from util import *

spark = get_spark("Question5_1")

employee_df = get_employee_df(spark)
department_df = get_department_df(spark)
country_df = get_country_df(spark)

employee_df.show()
department_df.show()
country_df.show()