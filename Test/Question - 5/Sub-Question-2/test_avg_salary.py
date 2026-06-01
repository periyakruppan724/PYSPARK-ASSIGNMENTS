import pytest

from src.question_5.sub_qn_2.util import (
    get_spark,
    get_employee_df
)

from pyspark.sql.functions import avg

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_avg_salary(spark):

    df = get_employee_df(spark)

    result = df.groupBy("department") \
        .agg(avg("salary").alias("avg_salary"))

    assert result.count() == 3