import pytest

from src.question_4.sub_qn_7.util import (
    get_spark,
    read_json_file
)

from pyspark.sql.functions import current_date

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_load_date_column(spark):

    df = read_json_file(
        spark,
        "employee.json"
    )

    result_df = df.withColumn(
        "load_date",
        current_date()
    )

    assert "load_date" in result_df.columns