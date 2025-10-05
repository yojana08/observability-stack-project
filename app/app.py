from flask import Flask, request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time
import random
import logging

app = Flask(__name__)

# Setup logging
logging.basicConfig(level=logging.INFO)

# Prometheus metrics
REQUEST_COUNT = Counter('request_count', 'Total Request Count', ['endpoint'])
REQUEST_LATENCY = Histogram('request_latency_seconds', 'Request latency', ['endpoint'])

@app.route("/")
def home():
    start = time.time()
    REQUEST_COUNT.labels(endpoint="/").inc()
    latency = random.uniform(0.1, 0.5)
    time.sleep(latency)
    REQUEST_LATENCY.labels(endpoint="/").observe(latency)
    logging.info("Home endpoint accessed")
    return "Hello, Observability World!"

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

@app.route("/error")
def error():
    REQUEST_COUNT.labels(endpoint="/error").inc()
    logging.error("Error endpoint accessed!")
    return "This endpoint always errors", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
