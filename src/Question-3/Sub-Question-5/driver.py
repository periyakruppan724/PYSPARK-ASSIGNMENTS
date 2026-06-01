from util import get_spark, get_log_df

spark = get_spark("Question5")

log_df = get_log_df(spark)

log_df.write \
    .option("header", True) \
    .option("delimiter", ",") \
    .option("quote", "\"") \
    .mode("overwrite") \
    .csv("output/login_csv")