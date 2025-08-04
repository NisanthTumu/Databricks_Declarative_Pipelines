import dlt

@dlt.table(
    name = "streaming_table"
)

def streaming_table():
 
    df = spark.readStream.table("dltnis.source.orders")
    return df


@dlt.table(
    name= "materialized_table"
)

def materialized_table():
    df= spark.read.table("dltnis.source.orders")
    return df


@dlt.view(
    name = "stream_view"
)

def stream_view():
    df = spark.readStream.table("dltnis.source.orders")
    return df


@dlt.view(
    name = "batch_view"
)

def batch_view():
    df = spark.read.table("dltnis.source.orders")
    return df
# DBTITLE 1)