import pytest

from src.question_1.sub_qn_3.util import (
    get_spark,
    get_purchase_df
)

from pyspark.sql.functions import collect_set

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_upgrade_customers(spark):

    purchase_df = get_purchase_df(spark)

    result = purchase_df.groupBy("customer") \
        .agg(
            collect_set("product_model")
            .alias("products")
        ) \
        .filter("""
            array_contains(products,'iphone13')
            and
            array_contains(products,'iphone14')
        """)

    customers = [
        row["customer"]
        for row in result.collect()
    ]

    assert sorted(customers) == [1, 3]