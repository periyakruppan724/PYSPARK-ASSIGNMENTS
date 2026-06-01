from util import get_spark, get_credit_card_df

spark = get_spark("Question1")

credit_card_df = get_credit_card_df(spark)

credit_card_df.show(truncate=False)