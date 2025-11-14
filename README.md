# MLOps Student Pass/Fail Prediction System

Complete MLOps integration using Flask, MongoDB, MLflow, and Docker Compose for predicting student pass/fail based on study and sleep habits.

## 📁 Complete Project Structure
```
Docker_MongoDB_Flask/
├── docker-compose.yml          # Orchestrates all 4 containers
├── .env                        # Environment variables
├── .dockerignore              # Docker ignore patterns
├── student_performance.csv     # Training dataset
├── README.md                  # This file
├── mlflow_server/             # MLflow Tracking Server
│   ├── Dockerfile
│   ├── entrypoint.sh
│   ├── artifacts/             # Model artifacts storage
│   └── mlflow.db             # Experiment tracking DB
├── trainer/                   # Model Training Container
│   ├── Dockerfile
│   └── train_model.py        # Training script
└── app/                       # Flask Web Application
    ├── Dockerfile
    ├── requirements.txt
    ├── app.py                # Flask API with MLflow integration
    └── templates/
        └── index.html        # Web interface
```

## 🏗️ System Architecture

### 4 Docker Containers:
1. **MongoDB** (Port 27017) - Stores predictions and input data
2. **MLflow Server** (Port 5001) - Tracks experiments, models, and metrics
3. **Trainer** - Trains ML model and logs to MLflow
4. **Flask Web** (Port 5000) - Serves predictions using trained model

## ✨ Features

- ✅ Train Logistic Regression model for student pass/fail prediction
- ✅ Track experiments and models in MLflow
- ✅ Load latest model from MLflow for predictions
- ✅ Store all predictions in MongoDB
- ✅ Beautiful web interface for predictions
- ✅ View prediction history
- ✅ Fully containerized with Docker Compose

## 🚀 Setup & Run

### Prerequisites
- Docker Desktop installed and running
- Docker Compose installed

### Step 1: Navigate to Project Directory
```powershell
cd c:\Users\Admin\Downloads\Docker_MongoDB_Flask
```

### Step 2: Build and Start All Containers
```powershell
docker-compose up --build
```

This will:
1. Start MongoDB container
2. Start MLflow tracking server
3. Train the model and log to MLflow
4. Start Flask web application

**Wait 20-30 seconds** for all services to initialize.

### Step 3: Access the Applications

- **Flask Web App**: http://localhost:5000
- **MLflow UI**: http://localhost:5001

### Step 4: Make Predictions

1. Open http://localhost:5000
2. Enter study hours (e.g., 8.0)
3. Enter sleep hours (e.g., 7.0)
4. Click "Predict"
5. View the prediction result and confidence
6. Check prediction history below

### Step 5: View MLflow Experiments

1. Open http://localhost:5001
2. Click on "Student_Pass_Fail_Prediction" experiment
3. View logged parameters, metrics, and models
4. Explore model artifacts

## 🛑 Stop the System

Press `Ctrl + C` in the terminal, then run:
```powershell
docker-compose down
```

To remove all data including volumes:
```powershell
docker-compose down -v
```

## 📊 Container Details

| Container | Port | Purpose |
|-----------|------|---------|
| flask_mongo_web | 5000 | Flask web application & prediction API |
| mlflow_server | 5001 | MLflow tracking UI |
| flask_mongo_mongo | 27017 | MongoDB database |
| ml_trainer | - | Trains model and exits |

## 🔧 Useful Commands

### View Container Logs
```powershell
# All containers
docker-compose logs -f

# Specific container
docker logs flask_mongo_web
docker logs mlflow_server
docker logs ml_trainer
```

### Restart Training
```powershell
# Retrain the model
docker-compose up trainer
```

### Check Container Status
```powershell
docker ps
```

### Access MongoDB Shell
```powershell
docker exec -it flask_mongo_mongo mongosh -u root -p example --authenticationDatabase admin
```

### View Predictions in MongoDB
```powershell
docker exec -it flask_mongo_mongo mongosh -u root -p example --authenticationDatabase admin
use flaskdb
db.predictions.find().pretty()
```

## 🔄 Complete Workflow

1. **Training Phase**:
   - Trainer container reads `student_performance.csv`
   - Trains Logistic Regression model
   - Logs parameters, metrics, and model to MLflow
   - Container exits after training

2. **Prediction Phase**:
   - Flask app loads latest model from MLflow
   - User enters study/sleep hours via web interface
   - Model makes prediction (Pass/Fail)
   - Result and input stored in MongoDB
   - User sees prediction with confidence score

3. **Tracking Phase**:
   - MLflow UI shows all experiments
   - View model versions and performance
   - Compare different runs

## 📝 API Endpoints

- `GET /` - Web interface
- `POST /predict` - Make prediction
  ```json
  {
    "study_hours": 8.0,
    "sleep_hours": 7.0
  }
  ```
- `GET /history` - Get prediction history
- `GET /health` - Health check

## 🐛 Troubleshooting

### Model Not Loading
```powershell
# Check if trainer completed
docker logs ml_trainer

# Restart training
docker-compose up --build trainer
```

### Port Already in Use
Modify ports in `docker-compose.yml`:
- Change `5000:5000` to `5002:5000` for Flask
- Change `5001:5000` to `5003:5000` for MLflow

### Rebuild Everything
```powershell
docker-compose down -v
docker-compose up --build --force-recreate
```

## 📦 Technologies Used

- **Flask** 2.3.3 - Web framework
- **MongoDB** 6.0 - Database
- **MLflow** 2.14 - ML tracking
- **scikit-learn** 1.3.0 - ML library
- **Pandas** 2.0.3 - Data manipulation
- **Docker & Docker Compose** - Containerization

## 🎯 Lab Task Completed

✅ Flask web interface with study/sleep hours input  
✅ MLflow tracking server container  
✅ Model training container with MLflow logging  
✅ MongoDB for prediction storage  
✅ Docker Compose orchestration  
✅ Complete MLOps pipeline  

## 👨‍💻 Author
Created for MLOps Integration Lab Task
