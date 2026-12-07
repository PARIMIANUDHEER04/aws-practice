import concurrent.futures
import requests

API_URL = "https://q3z5skivm3.execute-api.us-east-1.amazonaws.com/prod/data"
API_KEY = "tlBEDHGIig2FNs7LTaxcv51QOxU7SbfZ2bjHU8FN"

headers = {"x-api-key": API_KEY}


def send_request(i):
  # Unique query parameter forces a cache miss so API Gateway evaluates every request
  url = f"{API_URL}?attack={i}"
  try:
    response = requests.get(url, headers=headers, timeout=5)
    return response.status_code
  except Exception as e:
    return str(e)


print(
    "Launching parallel requests (20 threads simultaneously) to overwhelm the"
    " 5 RPS limit...\n"
)

# Fire 30 requests concurrently using a ThreadPoolExecutor
with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
  futures = [executor.submit(send_request, i) for i in range(1, 5000)]
  results = [
      future.result() for future in concurrent.futures.as_completed(futures)
  ]

# Tally the results
successes = results.count(200)
throttled = results.count(429)
others = [r for r in results if r not in (200, 429)]

print("\n--- Parallel Attack Summary ---")
print(f"Total Successful (200 OK): {successes}")
print(f"Total Throttled (429 Too Many Requests): {throttled}")
if others:
  print(f"Other responses/errors: {others}")