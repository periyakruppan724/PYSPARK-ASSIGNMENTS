from util import get_spark, get_credit_card_df
from pyspark.sql.functions import udf, col
from pyspark.sql.types import StringType

spark = get_spark("Question6")

credit_card_df = get_credit_card_df(spark)

def mask_card(card):
    return "*" * 12 + card[-4:]

mask_udf = udf(mask_card, StringType())

result_df = credit_card_df.withColumn(
    "masked_card_number",
    mask_udf(col("card_number"))
)

result_df.select(
    "card_number",
    "masked_card_number"
).show(truncate=False)