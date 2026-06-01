import pytest

from src.question_3.sub_qn_3.util import (
    get_spark,
    get_log_df
)

from pyspark.sql.functions import *

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_action_count(spark):

    df = get_log_df(spark)

    df = df.withColumn(
        "time_stamp",
        to_timestamp("time_stamp")
    )

    result = df.groupBy(
        "user_id"
    ).count()

    assert result.count() == 3