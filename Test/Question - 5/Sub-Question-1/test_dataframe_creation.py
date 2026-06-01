import pytest

from src.question_5.sub_qn_1.util import (
    get_spark,
    get_employee_df,
    get_department_df,
    get_country_df
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_employee_count(spark):
    assert get_employee_df(spark).count() == 7

def test_department_count(spark):
    assert get_department_df(spark).count() == 5

def test_country_count(spark):
    assert get_country_df(spark).count() == 3