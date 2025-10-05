# 🔭 Observability Stack Project

A complete observability stack for monitoring Flask applications using the ELK Stack (Elasticsearch, Logstash, Kibana), Prometheus, Grafana, and Alertmanager.


## Overview

This project demonstrates a production-ready observability stack that includes:

- **Metrics Collection**: Prometheus scrapes metrics from Flask application
- **Log Aggregation**: Logstash collects logs and sends them to Elasticsearch
- **Visualization**: Grafana for metrics dashboards, Kibana for log analysis
- **Alerting**: Alertmanager handles alerts from Prometheus rules
- **Application**: Sample Flask app with instrumented endpoints

## Architecture

```
┌─────────────┐
│  Flask App  │──────┐
│  (Port 5000)│      │
└─────────────┘      │
                     │ metrics
                     ▼
              ┌──────────────┐         ┌──────────────┐
              │  Prometheus  │────────▶│ Alertmanager │
              │  (Port 9090) │         │  (Port 9093) │
              └──────────────┘         └──────────────┘
                     │                        │
                     │ visualization          │ alerts
                     ▼                        ▼
              ┌──────────────┐         ┌──────────────┐
              │   Grafana    │         │  Flask App   │
              │  (Port 3000) │         │  /alerts     │
              └──────────────┘         └──────────────┘

┌─────────────┐
│  Flask App  │
│    Logs     │
└─────────────┘
       │
       │ file logs
       ▼
┌─────────────┐         ┌──────────────┐         ┌──────────────┐
│  Logstash   │────────▶│Elasticsearch │◀────────│   Kibana     │
│ (Port 5044) │         │  (Port 9200) │         │  (Port 5601) │
└─────────────┘         └──────────────┘         └──────────────┘
```

## Prerequisites

- Docker and Docker Compose (v3.9+)
- Python 3.8+
- 4GB RAM minimum (8GB recommended)
- Ports available: 3000, 5000, 5044, 5601, 9090, 9093, 9200, 9300

## Project Structure

```
obv/
├── docker-compose.yml          # Docker services configuration
├── app                         # Flask application
│   ├── requirements.txt          
│   ├── app.py  
│   └── Dockerfile                 
├── README.md                  
│
├── prometheus/
│   ├── prometheus.yml          # Prometheus configuration
│   └── rules.yml               # Alert rules
│
├── alertmanager/
│   └── alertmanager.yml        # Alertmanager configuration
│
├── elk/                        # Elastic Search configuration
│   ├── elasticsearch.yml        
│   ├── kibana.yml  
│   └── logstash.conf        
│
├── grafana/
│   └── provisioning/
│       └── dashboards/
│           └── dashboards.yml # Grafana datasources
│
└── logs/
    └── app.log                 # Application logs (generated)
```

## Installation

### Step 1: Clone or Create Project Directory

### Step 2: Create Configuration Files

Create all necessary configuration files as outlined in the project structure. Use the provided artifacts for each configuration file.

**Prometheus Configuration** (`prometheus/prometheus.yml`):

**Alert Rules** (`prometheus/alerts.yml`):

**Alertmanager Configuration** (`alertmanager/alertmanager.yml`):

**Logstash Configuration** (`elk/logstash.conf`):

**Grafana Datasources** (`grafana/provisioning/datasources/datasources.yml`):

### Step 3: Install Python Dependencies

```bash
pip3 install -r requirements.txt
```
## Configuration

### Prometheus Metrics

The Flask app exposes the following metrics:

- `request_count` - Total number of requests (by endpoint, method, status)
- `request_latency_seconds` - Request latency histogram
- `active_requests` - Current number of active requests
- `error_count` - Total number of errors by endpoint

### Alert Rules

Three alerts are configured:

1. **HighErrorRate**: Triggers when error rate exceeds 0.1 req/s
2. **HighLatency**: Triggers when 95th percentile latency exceeds 0.4s
3. **FlaskAppDown**: Triggers when Flask app is unreachable for 1 minute

### Start the Observability Stack

```bash
# Start all services
docker-compose up -d

# Check service status
docker-compose ps

### Run Flask Application

```bash
python3 app.py
```

The app will start on `http://localhost:5000`

### Access Services

| Service | URL | Credentials |
|---------|-----|-------------|
| Flask App | http://localhost:5000 | - |
| Prometheus | http://localhost:9090 | - |
| Grafana | http://localhost:3000 | admin/admin |
| Kibana | http://localhost:5601 | - |
| Elasticsearch | http://localhost:9200 | - |
| Alertmanager | http://localhost:9093 | - |

## Monitoring & Alerts

### Prometheus

1. **View Targets**: http://localhost:9090/targets
   - Verify Flask app is being scraped

2. **Query Metrics**:
   ```promql
   # Request rate
   rate(request_count[1m])
   
   # 95th percentile latency
   histogram_quantile(0.95, rate(request_latency_seconds_bucket[5m]))
   
   # Error rate
   rate(request_count{status="500"}[1m])
   ```

3. **View Alerts**: http://localhost:9090/alerts

### Grafana Dashboards

1. Login to Grafana (http://localhost:3000)
2. Go to **Dashboards** → **New** → **Import**
3. Create panels with queries:

**Request Rate**:
```promql
sum(rate(request_count[1m])) by (endpoint)
```

**Latency**:
```promql
histogram_quantile(0.95, sum(rate(request_latency_seconds_bucket[5m])) by (le, endpoint))
```

**Active Requests**:
```promql
active_requests
```

### Kibana Log Analysis

1. Open Kibana (http://localhost:5601)
2. Go to **Management** → **Stack Management** → **Index Patterns**
3. Create index pattern: `flask-logs-*`
4. Use `@timestamp` as time field
5. Go to **Discover** to view logs
