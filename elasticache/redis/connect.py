import json
import time
import redis

# 1. Connect to local Redis
redis_client = redis.Redis(host="clustercfg.emy-redis-cluster.asei6l.aps1.cache.amazonaws.com", port=6379, decode_responses=True,ssl=True,  ssl_cert_reqs=None,)

# Simulate a backend database
DATABASE = {
    "product:101": {
        "name": "Wireless Mechanical Keyboard",
        "price": 89.99,
        "stock": 42,
    },
    "product:102": {
        "name": "Ultra-Wide Gaming Monitor",
        "price": 399.99,
        "stock": 15,
    },
}


def get_product_from_database(product_id):
  """Simulates a slow, expensive database query"""
  print(
      f"   [DB QUERY] Hitting the database for product {product_id}... (Takes"
      " 2 seconds)"
  )
  time.sleep(2.0)
  return DATABASE.get(product_id, None)


def get_product(product_id):
  """Implements the Cache-Aside (Lazy Loading) Pattern"""
  cache_key = f"product:{product_id}"

  # --- STEP 1: Check the Cache first ---
  cached_data = redis_client.get(cache_key)

  if cached_data:
    print("🟢 [CACHE HIT!] Data fetched instantly from Redis RAM.")
    return json.loads(cached_data)

  # --- STEP 2: CACHE MISS ---
  print("🔴 [CACHE MISS!] Not in cache. Falling back to database...")
  product_data = get_product_from_database(f"product:{product_id}")

  if not product_data:
    return {"error": "Product not found"}

  # --- STEP 3: Populate the Cache with a TTL (60 seconds) ---
  redis_client.setex(cache_key, 60, json.dumps(product_data))
  print("   [CACHE UPDATE] Written to Redis cache with a 60-second TTL.")

  return product_data


if __name__ == "__main__":
  print("=== FIRST REQUEST (Should be a Cache Miss) ===")
  start_time = time.time()
  print(get_product("101"))
  print(f"Time taken: {time.time() - start_time:.2f} seconds\n")

  print("=== SECOND REQUEST (Should be a Cache Hit) ===")
  start_time = time.time()
  print(get_product("101"))
  print(f"Time taken: {time.time() - start_time:.2f} seconds\n")