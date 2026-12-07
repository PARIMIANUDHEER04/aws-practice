# 1. Create the S3 bucket (make sure region matches where you deploy)
aws s3 mb s3://docdb-deployment-bucket-unique-998877

# 2. Upload the zip package
aws s3 cp function.zip s3://docdb-deployment-bucket-unique-998877/function.zip