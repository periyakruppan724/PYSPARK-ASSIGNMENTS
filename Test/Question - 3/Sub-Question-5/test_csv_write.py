import pytest

from src.question_3.sub_qn_5.util import (
    get_spark,
    get_log_df
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_dataframe_exists(spark):

    df = get_log_df(spark)

    assert df.count() == 8

def test_column_count(spark):

    df = get_log_df(spark)

    assert len(df.columns) == 4