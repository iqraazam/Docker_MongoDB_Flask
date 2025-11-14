# 🚀 QUICK START GUIDE - MLOps Student Prediction System

## ⚡ Fast Commands to Run

### 1️⃣ Open PowerShell and Navigate to Project
```powershell
cd c:\Users\Admin\Downloads\Docker_MongoDB_Flask
```

### 2️⃣ Start All Containers (First Time)
```powershell
docker-compose up --build
```
**Wait 30 seconds for all services to start**

### 3️⃣ Access Applications
- **Prediction Web App**: http://localhost:5000
- **MLflow Dashboard**: http://localhost:5001

### 4️⃣ Stop Everything
Press `Ctrl + C` in terminal, then:
```powershell
docker-compose down
```

---

## 📋 Complete File Structure Created

```
Docker_MongoDB_Flask/
├── docker-compose.yml          ✅ 4 services orchestration
├── .env                        ✅ MongoDB credentials
├── .dockerignore              ✅ Docker ignore rules
├── README.md                  ✅ Full documentation
├── QUICKSTART.md              ✅ This file
├── student_performance.csv     ✅ Training data (102 records)
│
├── mlflow_server/             ✅ MLflow Container
│   ├── Dockerfile            
│   ├── entrypoint.sh         
│   ├── artifacts/            (will store models)
│   └── mlflow.db             (will store experiments)
│
├── trainer/                   ✅ Training Container
│   ├── Dockerfile            
│   └── train_model.py        (Logistic Regression training)
│
└── app/                       ✅ Flask Web Container
    ├── Dockerfile            
    ├── requirements.txt      (Flask + MLflow + MongoDB)
    ├── app.py                (ML Prediction API)
    └── templates/
        └── index.html        (Beautiful Web UI)
```

---

## 🎯 What Each Container Does

| Container | Port | Function |
|-----------|------|----------|
| **mongo** | 27017 | Stores all predictions |
| **mlflow** | 5001 | Tracks ML experiments & models |
| **trainer** | - | Trains model once, then exits |
| **web** | 5000 | Web interface + predictions |

---

## 🧪 Test the System

### Make a Prediction:
1. Open: http://localhost:5000
2. Enter: Study Hours = `8`, Sleep Hours = `7`
3. Click **Predict**
4. Result: **Pass ✅** (with confidence %)

### View in MLflow:
1. Open: http://localhost:5001
2. Click experiment: `Student_Pass_Fail_Prediction`
3. See: Accuracy, parameters, model artifact

---

## 🔧 Common Commands

```powershell
# Start (subsequent times)
docker-compose up

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop and remove everything
docker-compose down -v

# Rebuild from scratch
docker-compose up --build --force-recreate

# Check running containers
docker ps

# View specific container logs
docker logs flask_mongo_web
docker logs mlflow_server
docker logs ml_trainer
```

---

## 📊 How It Works

1. **Trainer** trains model → logs to **MLflow**
2. **Flask** loads model from **MLflow** → makes predictions
3. Predictions stored in **MongoDB**
4. User sees results on web interface

---

## ✅ All Lab Requirements Met

✅ Flask web interface  
✅ MongoDB storage  
✅ MLflow tracking  
✅ Docker Compose with 4 containers  
✅ Model training pipeline  
✅ Prediction API  
✅ Complete MLOps integration  

---

## 🎓 Expected Output

When you run `docker-compose up --build`:

```
✓ Building mlflow
✓ Building trainer  
✓ Building web
✓ Container mlflow_server       Started
✓ Container flask_mongo_mongo   Started
✓ Container ml_trainer          Started
✓ Container flask_mongo_web     Started
```

Then visit **http://localhost:5000** 🎉

---

## ⚠️ Troubleshooting

**Port 5000 already in use?**
```powershell
# Find process using port 5000
netstat -ano | findstr :5000
# Kill it (replace PID)
taskkill /PID <PID> /F
```

**Model not loading?**
```powershell
# Check trainer completed
docker logs ml_trainer
# Should see: "✅ Training completed successfully!"
```

**Need fresh start?**
```powershell
docker-compose down -v
docker-compose up --build --force-recreate
```

---

## 🎉 You're All Set!

Run the command and access the apps. Good luck! 🚀
