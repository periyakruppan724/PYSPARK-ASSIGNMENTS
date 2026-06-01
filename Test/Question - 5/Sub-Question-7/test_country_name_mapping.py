import pytest

from src.question_5.sub_qn_7.util import (
    get_spark,
    get_employee_df,
    get_country_df
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_country_name_column(spark):

    employee_df = get_employee_df(spark)
    country_df = get_country_df(spark)

    result = employee_df.join(
        country_df,
        employee_df.state ==
        country_df.country_code,
        "left"
    )

    assert "country_name" in result.columns