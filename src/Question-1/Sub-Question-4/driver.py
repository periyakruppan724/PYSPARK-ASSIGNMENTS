from util import get_spark,get_purchase_df,get_product_df
from pyspark.sql.functions import countDistinct

spark = get_spark("Question4")

purchase_df = get_purchase_df(spark)
product_df = get_product_df(spark)

total_products = product_df.select(
    countDistinct("product_model")
).collect()[0][0]

result = purchase_df.groupBy("customer") \
    .agg(
        countDistinct("product_model")
        .alias("product_count")
    ) \
    .filter(f"product_count={total_products}")

result.show()