import dlt
from pyspark.sql.functions import *

# staging area

@dlt.table(
    name = "staging_orders"
)

def staging_orders():
    df= spark.readStream.table("dltnis.source.orders")
    return df


@dlt.view(
    name = "transformed_orders"
)

def transformed_orders():
    df = spark.readStream.table("staging_orders")
    df = df.withColumn("order_status", lower(col("order_status")))
    return df


@dlt.table(
    name = "agg_orders"
)

def agg_orders():
    df = spark.readStream.table("transformed_orders")
    df = df.groupBy("order_status").count()
    return df