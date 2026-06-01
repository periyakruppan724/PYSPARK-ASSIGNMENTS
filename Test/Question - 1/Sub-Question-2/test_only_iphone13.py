import pytest

from src.question_1.sub_qn_2.util import (
    get_spark,
    get_purchase_df
)

from pyspark.sql.functions import collect_set

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_only_iphone13_customer(spark):

    purchase_df = get_purchase_df(spark)

    result = purchase_df.groupBy("customer") \
        .agg(
            collect_set("product_model")
            .alias("products")
        ) \
        .filter(
            "size(products)=1 and array_contains(products,'iphone13')"
        )

    assert result.count() == 1

    customer = result.collect()[0]["customer"]

    assert customer == 4