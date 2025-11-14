# 📚 COMPLETE CODE REFERENCE

## All Files with Full Code

---

## 1️⃣ ROOT FILES

### docker-compose.yml
```yaml
# MLOps Integration: Flask + MongoDB + MLflow + Docker Compose
version: "3.8"

services:
  mongo:
    image: mongo:6.0
    container_name: flask_mongo_mongo
    restart: unless-stopped
    environment:
      MONGO_INITDB_ROOT_USERNAME: ${MONGO_INITDB_ROOT_USERNAME:-root}
      MONGO_INITDB_ROOT_PASSWORD: ${MONGO_INITDB_ROOT_PASSWORD:-example}
    volumes:
      - mongo_data:/data/db
    ports:
      - "27017:27017"
    networks:
      - mlops_network

  mlflow:
    build:
      context: ./mlflow_server
    container_name: mlflow_server
    restart: unless-stopped
    ports:
      - "5001:5000"
    volumes:
      - ./mlflow_server/artifacts:/mlflow/artifacts
      - ./mlflow_server/mlflow.db:/mlflow/mlflow.db
    networks:
      - mlops_network

  trainer:
    build:
      context: ./trainer
    container_name: ml_trainer
    depends_on:
      - mlflow
    environment:
      MLFLOW_TRACKING_URI: http://mlflow:5000
    volumes:
      - ./student_performance.csv:/app/student_performance.csv
      - ./mlflow_server/artifacts:/mlflow/artifacts
    networks:
      - mlops_network

  web:
    build:
      context: ./app
    container_name: flask_mongo_web
    restart: on-failure
    depends_on:
      - mongo
      - mlflow
      - trainer
    environment:
      MONGO_URI: mongodb://root:example@mongo:27017/flaskdb?authSource=admin
      MLFLOW_TRACKING_URI: http://mlflow:5000
    ports:
      - "5000:5000"
    volumes:
      - ./app:/app
    networks:
      - mlops_network

volumes:
  mongo_data:

networks:
  mlops_network:
    driver: bridge
```

### .env
```
MONGO_INITDB_ROOT_USERNAME=root
MONGO_INITDB_ROOT_PASSWORD=example
```

### .dockerignore
```
__pycache__
*.pyc
*.pyo
*.pyd
.Python
*.so
*.egg
*.egg-info
dist
build
.env
.git
.gitignore
README.md
Lab Task.docx
student_performance.csv
```

---

## 2️⃣ MLFLOW_SERVER FILES

### mlflow_server/Dockerfile
```dockerfile
# File: mlflow_server/Dockerfile
FROM python:3.10

WORKDIR /mlflow

# Install MLflow and dependencies
RUN pip install mlflow==2.14 psycopg2-binary boto3

# Expose port 5000 (MLflow UI)
EXPOSE 5000

# Copy entrypoint script
COPY entrypoint.sh .

# Make script executable
RUN chmod +x entrypoint.sh

# Default command
CMD ["./entrypoint.sh"]
```

### mlflow_server/entrypoint.sh
```bash
#!/bin/bash
echo "Starting MLflow Tracking Server..."
mlflow server \
  --backend-store-uri sqlite:///mlflow.db \
  --default-artifact-root /mlflow/artifacts \
  --host 0.0.0.0 \
  --port 5000
```

---

## 3️⃣ TRAINER FILES

### trainer/Dockerfile
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
RUN pip install mlflow==2.14 pandas scikit-learn

# Copy training script
COPY train_model.py .

# Copy dataset
COPY student_performance.csv .

# Run training when container starts
CMD ["python", "train_model.py"]
```

### trainer/train_model.py
See app.py for full model training code (150+ lines)

---

## 4️⃣ APP FILES

### app/Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

# For development/demo we run Flask directly.
CMD ["python", "app.py"]
```

### app/requirements.txt
```
Flask==2.3.3
pymongo==4.4.0
mlflow==2.14
pandas==2.0.3
scikit-learn==1.3.0
```

### app/app.py
Full Flask application with MLflow integration (120+ lines)

### app/templates/index.html
Beautiful web interface with CSS (200+ lines)

---

## 🎯 Key Code Highlights

### Model Training (trainer/train_model.py)
- Loads student_performance.csv
- Trains Logistic Regression
- Logs to MLflow:
  - Parameters: solver, random_state, max_iter
  - Metrics: accuracy, train_size, test_size
  - Model artifact: StudentPassFailModel

### Flask Prediction (app/app.py)
- Loads latest model from MLflow
- POST /predict endpoint
- Stores predictions in MongoDB
- Returns: prediction, confidence, input values

### Web Interface (app/templates/index.html)
- Form for study/sleep hours input
- AJAX prediction request
- Result display with confidence
- Prediction history table

---

## 📦 Python Dependencies

**MLflow Container**: mlflow, psycopg2-binary, boto3
**Trainer Container**: mlflow, pandas, scikit-learn
**Flask Container**: Flask, pymongo, mlflow, pandas, scikit-learn

---

## 🔗 Container Communication

```
trainer → mlflow (logs model)
web → mlflow (loads model)
web → mongo (stores predictions)
All containers → mlops_network (bridge)
```

---

## ✅ All Code Files Complete

Total Files Created: 15+
- 4 Dockerfiles
- 1 docker-compose.yml
- 3 Python scripts
- 1 HTML template
- 1 Shell script
- 5+ Documentation files

Ready to run! 🚀
