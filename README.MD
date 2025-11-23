# Mini API Performance Tester

A lightweight, single-file Python tool to measure API performance.  
It sends multiple requests to an endpoint and reports:

- Latency for each request  
- Average latency  
- 95th percentile  
- Status codes  

This project is intentionally small and fast to run, designed to simulate basic performance validation similar to what a Performance Test Engineer does before full-scale load testing.

---

## 🚀 How It Works

The script:

1. Sends repeated GET requests to a target API endpoint  
2. Measures response time for each request  
3. Calculates:
   - Average latency  
   - 95th percentile  
   - Min/Max times  
4. Prints results cleanly to the terminal  

---

## 📌 Example Usage

Run the script:

```bash
python test_api_performance.py

## Output looks like this
Request 1: 120 ms (status 200)
Request 2: 115 ms (status 200)
...

Average latency: 118 ms  
95th percentile: 140 ms  
