from util import get_spark, get_log_df

spark = get_spark("Question6")

spark.sql("CREATE DATABASE IF NOT EXISTS user")

log_df = get_log_df(spark)

log_df.write \
    .mode("overwrite") \
    .saveAsTable("user.login_details")

print("Table Created Successfully")