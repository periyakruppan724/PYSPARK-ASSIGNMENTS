import pytest

from src.question_2.sub_qn_3.util import (
    get_spark,
    get_credit_card_df
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()


def test_repartition_to_five(spark):

    df = get_credit_card_df(spark)

    repartition_df = df.repartition(5)

    assert repartition_df.rdd.getNumPartitions() == 5