from pyspark.sql import SparkSession
from pyspark.sql.types import *

def get_spark(app_name):
    return SparkSession.builder.appName(app_name).getOrCreate()

def get_purchase_df(spark):

    schema = StructType([
        StructField("customer", IntegerType(), True),
        StructField("product_model", StringType(), True)
    ])

    data = [
        (1,"iphone13"),
        (1,"dell i5 core"),
        (2,"iphone13"),
        (2,"dell i5 core"),
        (3,"iphone13"),
        (3,"dell i5 core"),
        (1,"dell i3 core"),
        (1,"hp i5 core"),
        (1,"iphone14"),
        (3,"iphone14"),
        (4,"iphone13")
    ]

    return spark.createDataFrame(data, schema)