import pytest

from src.question_5.sub_qn_4.util import (
    get_spark,
    get_employee_df
)

from pyspark.sql.functions import col

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_bonus_column_exists(spark):

    df = get_employee_df(spark)

    result = df.withColumn(
        "bonus",
        col("salary") * 2
    )

    assert "bonus" in result.columns