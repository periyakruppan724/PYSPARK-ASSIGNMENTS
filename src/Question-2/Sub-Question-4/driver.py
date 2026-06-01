from util import get_spark, get_credit_card_df

spark = get_spark("Question4")

credit_card_df = get_credit_card_df(spark)

original_partition = credit_card_df.rdd.getNumPartitions()

repartition_df = credit_card_df.repartition(5)

coalesce_df = repartition_df.coalesce(
    original_partition
)

print(
    "Partitions After Coalesce:",
    coalesce_df.rdd.getNumPartitions()
)