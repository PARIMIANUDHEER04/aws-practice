import os
from pathlib import Path
from dotenv import load_dotenv
import boto3

env_path = Path(__file__).resolve().parent.parent.parent / '.env.aws'
load_dotenv(dotenv_path=env_path)

aws_region = os.getenv('AWS_REGION', 'ap-south-1')

sns_client = boto3.client('sns', region_name=aws_region)

topic_arn = 'arn:aws:sns:ap-south-1:500544879420:OperationsTopic.fifo'

print(f"Publishing messages to FIFO topic: {topic_arn}\n")

for i in range(1, 4):
    try:
        response = sns_client.publish(
            TopicArn=topic_arn,
            Message=f'{{"sequence_number": {i}, "item": "Box"}}',
            MessageGroupId='inventory-group-1',
        )
        print(f"Successfully published message {i} | MessageId: {response['MessageId']}")
    except Exception as e:
        print(f"Failed to publish message {i}: {e}")

print("\nPublishing complete! Check your Lambda CloudWatch logs to verify processing order.")