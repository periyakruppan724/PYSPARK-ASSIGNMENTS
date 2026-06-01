import pytest

from src.question_4.sub_qn_5.util import (
    get_spark,
    read_json_file
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_filter_id_column(spark):

    df = read_json_file(
        spark,
        "employee.json"
    )

    assert "id" in df.columns