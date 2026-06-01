from util import get_spark, get_credit_card_df

spark = get_spark("Question2")

credit_card_df = get_credit_card_df(spark)

print(
    "Number Of Partitions:",
    credit_card_df.rdd.getNumPartitions()
)