import pytest

from src.question_5.sub_qn_5.util import (
    get_spark,
    get_employee_df
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_column_order(spark):

    df = get_employee_df(spark)

    result = df.select(
        "employee_id",
        "employee_name",
        "salary",
        "state",
        "age",
        "department"
    )

    assert result.columns == [
        "employee_id",
        "employee_name",
        "salary",
        "state",
        "age",
        "department"
    ]