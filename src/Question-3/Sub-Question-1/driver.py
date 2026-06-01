from util import get_spark, get_log_df

spark = get_spark("Question1")

log_df = get_log_df(spark)

log_df.show(truncate=False)