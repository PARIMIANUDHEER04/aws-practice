import json
import random
import time
import boto3

client = boto3.client('firehose', region_name='ap-south-1')
STREAM_NAME = 'truck-telemetry-firehose'

trucks = ['TRUCK-101', 'TRUCK-102', 'TRUCK-103', 'TRUCK-104']
locations = ['NY-Route-95', 'TX-Route-35', 'CA-Route-5', 'FL-Route-75']

print('Starting truck telemetry producer...')

while True:
  payload = {
      'truck_id': random.choice(trucks),
      'driver_license': f'DL-{random.randint(10000000, 99999999)}',
      'speed': random.randint(45, 85),
      'location': random.choice(locations),
      'timestamp': int(time.time()),
  }

  try:
    response = client.put_record(
        DeliveryStreamName=STREAM_NAME, Record={'Data': json.dumps(payload)}
    )
    print(
        f"Sent telemetry for {payload['truck_id']} | RecordId:"
        f" {response['RecordId']}"
    )
  except Exception as e:
    print(f'Error sending record: {e}')

  time.sleep(0.5)