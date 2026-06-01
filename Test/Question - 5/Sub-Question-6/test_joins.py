import pytest

from src.question_5.sub_qn_6.util import (
    get_spark,
    get_employee_df,
    get_department_df
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_inner_join(spark):

    employee_df = get_employee_df(spark)
    department_df = get_department_df(spark)

    result = employee_df.join(
        department_df,
        employee_df.department ==
        department_df.dept_id,
        "inner"
    )

    assert result.count() == 7


def test_left_join(spark):

    employee_df = get_employee_df(spark)
    department_df = get_department_df(spark)

    result = employee_df.join(
        department_df,
        employee_df.department ==
        department_df.dept_id,
        "left"
    )

    assert result.count() == 7