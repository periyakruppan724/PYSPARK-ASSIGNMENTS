import pytest

from src.question_5.sub_qn_8.util import (
    get_spark,
    get_employee_df,
    get_country_df
)

from pyspark.sql.functions import current_date

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_load_date_column(spark):

    employee_df = get_employee_df(spark)

    result = employee_df.withColumn(
        "load_date",
        current_date()
    )

    assert "load_date" in result.columns