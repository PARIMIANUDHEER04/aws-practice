import json
import random
import time
import boto3

client = boto3.client('kinesis', region_name='ap-south-1')
STREAM_NAME = 'transactions-stream'

accounts = ['ACC-991', 'ACC-442', 'ACC-103', 'ACC-884']

print('Starting transaction simulator...')

while True:
  # Occasionally simulate a massive fraudulent transaction spike
  is_fraud_spike = random.random() < 0.1
  amount = random.randint(1500, 6000) if is_fraud_spike else random.randint(10, 200)

  payload = {
      'account_id': random.choice(accounts),
      'amount': amount,
      'merchant': f'Store-{random.randint(1, 20)}',
      'timestamp': int(time.time()),
  }

  try:
    response = client.put_record(
        StreamName=STREAM_NAME,
        Data=json.dumps(payload),
        PartitionKey=payload['account_id'],  # Grouped by account
    )
    print(
        f"Sent transaction: ${payload['amount']} for account"
        f" {payload['account_id']}"
    )
  except Exception as e:
    print(f'Error: {e}')

  time.sleep(0.5)