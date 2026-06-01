import pytest

from src.question_2.sub_qn_1.util import (
    get_spark,
    get_credit_card_df
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()


def test_credit_card_count(spark):

    df = get_credit_card_df(spark)

    assert df.count() == 5


def test_credit_card_columns(spark):

    df = get_credit_card_df(spark)

    assert df.columns == [
        "card_number"
    ]