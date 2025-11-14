#!/bin/bash
echo "Starting MLflow Tracking Server..."

# Create directories
mkdir -p /mlflow/artifacts
mkdir -p /mlflow/mlruns

# Start MLflow server
cd /mlflow
mlflow server \
  --backend-store-uri /mlflow/mlruns \
  --default-artifact-root /mlflow/artifacts \
  --host 0.0.0.0 \
  --port 5000
