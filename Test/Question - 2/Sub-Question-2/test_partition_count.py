import pytest

from src.question_2.sub_qn_2.util import (
    get_spark,
    get_credit_card_df
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()


def test_partition_exists(spark):

    df = get_credit_card_df(spark)

    assert df.rdd.getNumPartitions() >= 1