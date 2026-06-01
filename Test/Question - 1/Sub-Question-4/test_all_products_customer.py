import pytest

from src.question_1.sub_qn_4.util import (
    get_spark,
    get_purchase_df,
    get_product_df
)

from pyspark.sql.functions import countDistinct

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_customer_bought_all_products(spark):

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
        .filter(
            f"product_count={total_products}"
        )

    assert result.count() == 1

    customer = result.collect()[0]["customer"]

    assert customer == 1