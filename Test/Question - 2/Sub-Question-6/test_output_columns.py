import pytest

from src.question_2.sub_qn_6.util import (
    get_spark,
    get_credit_card_df
)

from pyspark.sql.functions import udf, col
from pyspark.sql.types import StringType

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()


def test_output_columns(spark):

    df = get_credit_card_df(spark)

    def mask_card(card):
        return "*" * 12 + card[-4:]

    mask_udf = udf(
        mask_card,
        StringType()
    )

    result_df = df.withColumn(
        "masked_card_number",
        mask_udf(col("card_number"))
    )

    assert result_df.columns == [
        "card_number",
        "masked_card_number"
    ]


def test_output_count(spark):

    df = get_credit_card_df(spark)

    assert df.count() == 5