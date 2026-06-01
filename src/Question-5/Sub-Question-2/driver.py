from util import *
from pyspark.sql.functions import avg

spark = get_spark("Question5_2")

employee_df = get_employee_df(spark)

employee_df.groupBy("department") \
    .agg(avg("salary").alias("avg_salary")) \
    .show()