from util import get_spark, get_credit_card_df

spark = get_spark("Question3")

credit_card_df = get_credit_card_df(spark)

repartition_df = credit_card_df.repartition(5)

print(
    "Partitions After Repartition:",
    repartition_df.rdd.getNumPartitions()
)