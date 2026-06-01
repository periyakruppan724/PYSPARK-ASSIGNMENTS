import pytest

from src.question_4.sub_qn_2.util import (
    get_spark,
    read_json_file
)

from pyspark.sql.functions import col

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_flatten_dataframe(spark):

    df = read_json_file(
        spark,
        "employee.json"
    )

    flatten_df = df.select(
        col("id")
    )

    assert flatten_df.count() > 0