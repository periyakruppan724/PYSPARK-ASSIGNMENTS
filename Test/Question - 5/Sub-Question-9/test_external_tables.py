import pytest

from src.question_5.sub_qn_9.util import (
    get_spark
)

@pytest.fixture(scope="module")
def spark():
    spark = get_spark("test")
    yield spark
    spark.stop()

def test_spark_session(spark):

    assert spark is not None

def test_database_creation(spark):

    spark.sql(
        "CREATE DATABASE IF NOT EXISTS employee"
    )

    databases = [
        row.namespace
        for row in spark.sql(
            "SHOW DATABASES"
        ).collect()
    ]

    assert "employee" in databases