from util import get_spark, get_log_df

spark = get_spark("Question2")

log_df = get_log_df(spark)

new_columns = [
    "log_id",
    "user_id",
    "user_activity",
    "time_stamp"
]

for old_col, new_col in zip(log_df.columns, new_columns):
    log_df = log_df.withColumnRenamed(old_col, new_col)

log_df.show()