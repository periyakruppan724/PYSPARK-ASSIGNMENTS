from pyspark.sql import SparkSession

def get_spark(app_name):
    return SparkSession.builder \
        .appName(app_name) \
        .enableHiveSupport() \
        .getOrCreate()

def read_json_file(spark, file_path):
    return spark.read \
        .option("multiline", True) \
        .json(file_path)