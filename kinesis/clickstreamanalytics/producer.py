import json
import random
import time
import boto3
from botocore.exceptions import ClientError

# Initialize Kinesis client (adjust region as needed)
client = boto3.client("kinesis", region_name="ap-south-1")
STREAM_NAME = "ecommerce-clickstream"

users = ["user_101", "user_102", "user_103", "user_104", "user_105"]
actions = ["click", "add_to_cart", "purchase", "view_page"]

print(f"Starting producer... pushing records to Kinesis stream: {STREAM_NAME}")

def put_record_with_backoff(payload, partition_key):
    retries = 5
    backoff = 1  # initial backoff in seconds

    for attempt in range(retries):
        try:
            response = client.put_record(
                StreamName=STREAM_NAME,
                Data=json.dumps(payload),
                PartitionKey=partition_key  # Same user_id always goes to the same shard
            )
            print(f"Sent: {payload['action']} for {partition_key} | Shard ID: {response['ShardId']}")
            return
        except ClientError as e:
            error_code = e.response['Error']['Code']
            if error_code == 'ProvisionedThroughputExceededException':
                print(f"Throttled! Retrying in {backoff} seconds... (Attempt {attempt + 1}/{retries})")
                time.sleep(backoff)
                backoff *= 2  # Exponential increase
            else:
                print(f"Unexpected error: {e}")
                raise e
    print("Max retries reached. Dropping record.")

while True:
    user_id = random.choice(users)
    payload = {
        "user_id": user_id,
        "action": random.choice(actions),
        "item_id": f"item_{random.randint(1, 50)}",
        "timestamp": int(time.time())
    }

    put_record_with_backoff(payload, user_id)
    
    # Adjust sleep speed to control input rate
    time.sleep(0.05)