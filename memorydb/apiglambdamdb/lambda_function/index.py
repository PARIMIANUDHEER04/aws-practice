import json
import os
import redis

# Establish connection globally to reuse across Lambda container warm invocations
HOST = os.environ['MEMORYDB_HOST']
PORT = int(os.environ['MEMORYDB_PORT'])
USER = os.environ['MEMORYDB_USER']
PASS = os.environ['MEMORYDB_PASS']

def lambda_handler(event, context):
    try:
        r = redis.Redis(
            host=HOST,
            port=PORT,
            username=USER,
            password=PASS,
            ssl=True,
            ssl_cert_reqs=None,
            decode_responses=True  # Automatically decodes Redis byte responses to strings
        )
        
        params = event.get('queryStringParameters') or {}
        user_id = params.get('user_id', 'guest_user')
        item = params.get('item')  # Returns None if no item is passed
        
        cart_key = f"session:{user_id}"
        
        # If an item parameter is present, increment its value in the hash
        if item:
            r.hincrby(cart_key, item, 1)
            r.expire(cart_key, 1800)  # Refresh 30-minute session TTL
            action_status = "Item added/incremented"
        else:
            action_status = "Cart retrieved (read-only)"
        
        # Read the current memory state from MemoryDB
        raw_cart = r.hgetall(cart_key)
        cart = {k: int(v) for k, v in raw_cart.items()}
        
        return {
            'statusCode': 200,
            'body': json.dumps({
                "status": action_status,
                "user": user_id,
                "cart": cart
            })
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({"error": str(e)})
        }