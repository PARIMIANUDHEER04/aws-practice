import json
import base64
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('UserCarts')

def lambda_handler(event, context):
    print(f"Received {len(event['Records'])} records from Kinesis.")
    
    for record in event['Records']:
        # Kinesis data payload is base64 encoded
        payload_bytes = base64.b64decode(record['kinesis']['data'])
        payload = json.loads(payload_bytes.decode('utf-8'))
        
        user_id = payload['user_id']
        action = payload['action']
        item_id = payload['item_id']
        
        print(f"Processing action '{action}' for user '{user_id}'")
        
        # Write state to DynamoDB if user added an item to cart
        if action == 'add_to_cart':
            table.put_item(
                Item={
                    'user_id': user_id,
                    'last_action': action,
                    'last_item': item_id,
                    'timestamp': payload['timestamp']
                }
            )
            print(f"Updated DynamoDB cart for {user_id} with item {item_id}")
            
    return "Successfully processed Kinesis batch."