import pytest

from src.question_3.sub_qn_4.util import (
    get_spark,
    get_log_df
)

from pyspark.sql.functions import to_date

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_login_date_column(spark):

    df = get_log_df(spark)

    result_df = df.withColumn(
        "login_date",
        to_date("time_stamp")
    )

    assert "login_date" in result_df.columns