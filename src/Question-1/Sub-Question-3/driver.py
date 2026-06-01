from util import get_spark,get_purchase_df
from pyspark.sql.functions import collect_set

spark = get_spark("Question3")

purchase_df = get_purchase_df(spark)

result = purchase_df.groupBy("customer") \
    .agg(collect_set("product_model").alias("products")) \
    .filter("""
        array_contains(products,'iphone13')
        AND
        array_contains(products,'iphone14')
    """)

result.show()