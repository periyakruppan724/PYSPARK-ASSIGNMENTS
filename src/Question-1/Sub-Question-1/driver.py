from util import get_spark, get_purchase_df, get_product_df
from pyspark.sql.functions import (
    collect_set,
    countDistinct
)

def main():

    spark = get_spark("PySpark Assignment")

    purchase_df = get_purchase_df(spark)
    product_df = get_product_df(spark)

    print("PURCHASE DATA")
    purchase_df.show()

    print("PRODUCT DATA")
    product_df.show()