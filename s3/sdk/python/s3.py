from dotenv import load_dotenv
from pathlib import Path
import boto3
import os
import random
import string
#from boto3.exceptions import ClientError

load_dotenv(Path(__file__).resolve().parents[3] / ".env.aws")

s3 = boto3.client("s3")

temp_dir = Path("./temp")
temp_dir.mkdir(exist_ok=True)
bucket_name='aws-temp-500544879420-ap-south-1-an'

for i in range(1, 2):
    file_name = f"file_{i}.txt"
    file_path = temp_dir / file_name

    content = "\n".join(
        "".join(random.choices(string.ascii_letters + string.digits + " ", k=100))
        for _ in range(5)
    )

    with open(file_path, "w") as f:
        f.write(content)

for file_path in temp_dir.glob("*"):

    key = file_path.name

    try:
        s3.head_object(Bucket=bucket_name,Key=key)
    except:
        s3.upload_file(
            str(file_path),
            bucket_name,
            key
        )


     