import pytest

from src.question_4.sub_qn_3.util import (
    get_spark,
    read_json_file
)

from pyspark.sql.functions import explode

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_original_count(spark):

    df = read_json_file(
        spark,
        "employee.json"
    )

    assert df.count() > 0