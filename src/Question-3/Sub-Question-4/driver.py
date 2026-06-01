from util import get_spark, get_log_df
from pyspark.sql.functions import *

spark = get_spark("Question4")

log_df = get_log_df(spark)

result_df = log_df.withColumn(
    "login_date",
    to_date("time_stamp")
)

result_df.show()