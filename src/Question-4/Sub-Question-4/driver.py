from util import get_spark, read_json_file
from pyspark.sql.functions import explode
from pyspark.sql.functions import explode_outer
from pyspark.sql.functions import posexplode

spark = get_spark("Question4_4")

df = read_json_file(
    spark,
    "employee.json"
)

print("EXPLODE")

df.select(
    "id",
    explode("employee.skills")
).show()

print("EXPLODE OUTER")

df.select(
    "id",
    explode_outer("employee.skills")
).show()

print("POSEXPLODE")

df.select(
    "id",
    posexplode("employee.skills")
).show()