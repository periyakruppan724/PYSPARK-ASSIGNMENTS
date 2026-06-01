import pytest

from src.question_2.sub_qn_4.util import (
    get_spark,
    get_credit_card_df
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()


def test_coalesce_partition(spark):

    df = get_credit_card_df(spark)

    original_partition = df.rdd.getNumPartitions()

    repartition_df = df.repartition(5)

    coalesce_df = repartition_df.coalesce(
        original_partition
    )

    assert (
        coalesce_df.rdd.getNumPartitions()
        == original_partition
    )