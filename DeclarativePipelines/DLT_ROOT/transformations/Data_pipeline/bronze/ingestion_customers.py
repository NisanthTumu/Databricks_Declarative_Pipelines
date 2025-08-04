import dlt

customers_rules = {
        "rule1" : "customer_id IS NOT NULL",
        "rule2" : "customer_name IS NOT NULL"
    }


@dlt.table(
    name = "customers_stg"
)

@dlt.expect_all_or_drop(customers_rules)
def customers_stg():
  df = spark.readStream.table("dltnis.source.customers")
  return df