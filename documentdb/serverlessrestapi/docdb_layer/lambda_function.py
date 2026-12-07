import os
import json
import pymongo

_client = None

def get_database():
    global _client
    if _client is not None:
        return _client.get_database("ecommerce")

    mongo_uri = os.environ.get("MONGODB_URI")
    
    # Point directly to the certificate extracted from the Lambda Layer
    ca_file_path = "/opt/certs/global-bundle.pem"

    _client = pymongo.MongoClient(
        mongo_uri,
        tls=True,
        tlsCAFile=ca_file_path,
        replicaSet="rs0",
        readPreference="secondaryPreferred",
        retryWrites=False
    )
    
    return _client.get_database("ecommerce")

def lambda_handler(event, context):
    try:
        db = get_database()
        collection = db["products"]

        request_context = event.get("requestContext", {})
        http_method = request_context.get("http", {}).get("method") or event.get("httpMethod")

        if http_method == "GET":
            products = list(collection.find({}, {"_id": 0}).limit(50))
            return {
                "statusCode": 200,
                "headers": {"Content-Type": "application/json"},
                "body": json.dumps({"success": True, "data": products})
            }

        if http_method == "POST":
            body = json.loads(event.get("body") or "{}")
            new_product = {
                "name": body.get("name", "Generic Item"),
                "price": body.get("price", 10.00),
                "category": body.get("category", "General")
            }
            
            result = collection.insert_one(new_product)
            
            return {
                "statusCode": 201,
                "headers": {"Content-Type": "application/json"},
                "body": json.dumps({
                    "success": True, 
                    "message": "Inserted successfully",
                    "insertedId": str(result.inserted_id)
                })
            }

        return {
            "statusCode": 405,
            "body": json.dumps({"message": "Method Not Allowed"})
        }

    except Exception as e:
        print(f"Database error: {str(e)}")
        return {
            "statusCode": 500,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"success": False, "error": str(e)})
        }