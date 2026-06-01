from util import *
from pyspark.sql.functions import col

spark = get_spark("Question5_4")

employee_df = get_employee_df(spark)

employee_df = employee_df.withColumn(
    "bonus",
    col("salary") * 2
)

employee_df.show()