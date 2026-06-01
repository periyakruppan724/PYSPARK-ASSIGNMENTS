import pytest

from src.question_4.sub_qn_8.util import (
    get_spark,
    read_json_file
)

from pyspark.sql.functions import (
    current_date,
    year,
    month,
    dayofmonth
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_partition_columns(spark):

    df = read_json_file(
        spark,
        "employee.json"
    )

    df = df.withColumn(
        "load_date",
        current_date()
    )

    df = df.withColumn(
        "year",
        year("load_date")
    )

    df = df.withColumn(
        "month",
        month("load_date")
    )

    df = df.withColumn(
        "day",
        dayofmonth("load_date")
    )

    assert "year" in df.columns
    assert "month" in df.columns
    assert "day" in df.columns