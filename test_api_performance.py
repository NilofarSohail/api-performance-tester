import requests
import time
import statistics

URL = "https://jsonplaceholder.typicode.com/posts/1"  # sample public API
REQUESTS = 50

latencies = []
errors = 0

print("Starting API Performance Test...\n")

for i in range(REQUESTS):
    start = time.time()
    try:
        response = requests.get(URL)
        latency = (time.time() - start) * 1000  # ms
        latencies.append(latency)

        if response.status_code != 200:
            errors += 1

        print(f"Request {i+1}: {latency:.2f} ms, Status: {response.status_code}")

    except Exception as e:
        errors += 1
        print(f"Request {i+1}: ERROR - {e}")

print("\n===== RESULTS =====")

print(f"Total Requests: {REQUESTS}")
print(f"Errors: {errors}")
print(f"Avg Latency: {statistics.mean(latencies):.2f} ms")
print(f"p95 Latency: {statistics.quantiles(latencies, n=20)[18]:.2f} ms")
print(f"p99 Latency: {statistics.quantiles(latencies, n=100)[98]:.2f} ms")
print(f"Fastest: {min(latencies):.2f} ms")
print(f"Slowest: {max(latencies):.2f} ms")