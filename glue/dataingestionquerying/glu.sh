aws s3 cp titanic.csv s3://my-glue-datalake-crawler-ACCOUNT_ID/raw-customers/titanic.csv


aws glue start-crawler --name titanic-s3-crawler