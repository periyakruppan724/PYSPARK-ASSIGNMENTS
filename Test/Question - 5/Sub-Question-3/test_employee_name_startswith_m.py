import pytest

from src.question_5.sub_qn_3.util import (
    get_spark,
    get_employee_df,
    get_department_df
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_employee_name_start_m(spark):

    employee_df = get_employee_df(spark)

    result = employee_df.filter(
        employee_df.employee_name.startswith("m")
    )

    assert result.count() == 2