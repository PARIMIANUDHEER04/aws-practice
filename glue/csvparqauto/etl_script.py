import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# Initialize Glue Context
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)

# Constant S3 Path
parquet_output_path = "s3://my-titanic-lakehouse-static-demo-bucket/parquet-titanic/"

# 1. Read Raw CSV Table from Glue Data Catalog
datasource = glueContext.create_dynamic_frame.from_catalog(
    database = "titanic_db",
    table_name = "titanic_csv_fixed"
)

# 2. Write Data out in Parquet Format Partitioned by 'pclass'
glueContext.write_dynamic_frame.from_options(
    frame = datasource,
    connection_type = "s3",
    connection_options = {
        "path": parquet_output_path,
        "partitionKeys": ["pclass"]
    },
    format = "parquet"
)

job.commit()