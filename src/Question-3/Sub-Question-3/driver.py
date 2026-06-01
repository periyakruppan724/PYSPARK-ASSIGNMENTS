from util import get_spark, get_log_df
from pyspark.sql.functions import *

spark = get_spark("Question3")

log_df = get_log_df(spark)

log_df = log_df.withColumn(
    "time_stamp",
    to_timestamp("time_stamp")
)

max_date = log_df.select(
    max("time_stamp")
).collect()[0][0]

result_df = log_df.filter(
    col("time_stamp") >= date_sub(lit(max_date), 7)
).groupBy("user_id").count()

result_df.show()