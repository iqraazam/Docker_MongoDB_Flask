from flask import Flask, request, render_template, jsonify
from pymongo import MongoClient
import os
import mlflow
import mlflow.sklearn
import pandas as pd
from datetime import datetime
import time

app = Flask(__name__)

# MongoDB connection
mongo_uri = os.environ.get("MONGO_URI", "mongodb://localhost:27017/flaskdb")
client = MongoClient(mongo_uri)
db = client["flaskdb"]
predictions_collection = db["predictions"]

# MLflow configuration
mlflow_uri = os.environ.get("MLFLOW_TRACKING_URI", "http://mlflow:5000")
mlflow.set_tracking_uri(mlflow_uri)

# Global variable to store loaded model
loaded_model = None

def load_latest_model():
    """Load the latest model from MLflow"""
    global loaded_model
    try:
        print("Loading latest model from MLflow...")
        # Get the latest version of the registered model
        client_mlflow = mlflow.MlflowClient()
        model_name = "StudentPassFailModel"
        
        # Try to get latest version using search
        try:
            from mlflow.entities.model_registry import ModelVersion
            latest_versions = client_mlflow.search_model_versions(f"name='{model_name}'")
            
            if not latest_versions:
                print("No model found. Please train the model first.")
                return None
            
            # Sort by version number and get latest
            latest_versions.sort(key=lambda x: int(x.version), reverse=True)
            latest_version = latest_versions[0].version
            model_uri = f"models:/{model_name}/{latest_version}"
            
            print(f"Loading model version: {latest_version}")
            loaded_model = mlflow.sklearn.load_model(model_uri)
            print("✅ Model loaded successfully!")
            return loaded_model
            
        except Exception as e:
            print(f"Registry method failed: {e}")
            # Fallback: try to load from latest run in experiment
            print("Trying to load from experiment runs...")
            experiment = client_mlflow.get_experiment_by_name("Student_Pass_Fail_Prediction")
            if experiment:
                runs = client_mlflow.search_runs(experiment_ids=[experiment.experiment_id], max_results=1)
                if runs:
                    run_id = runs[0].info.run_id
                    model_uri = f"runs:/{run_id}/model"
                    print(f"Loading model from run: {run_id}")
                    loaded_model = mlflow.sklearn.load_model(model_uri)
                    print("✅ Model loaded successfully!")
                    return loaded_model
            return None
            
    except Exception as e:
        print(f"Error loading model: {e}")
        return None

@app.route('/')
def index():
    """Home page with prediction form"""
    # Get recent predictions
    recent_predictions = list(predictions_collection.find({}, {"_id": 0}).sort("timestamp", -1).limit(10))
    return render_template('index.html', predictions=recent_predictions)

@app.route('/predict', methods=['POST'])
def predict():
    """Make prediction using MLflow model"""
    try:
        data = request.get_json()
        study_hours = float(data.get('study_hours'))
        sleep_hours = float(data.get('sleep_hours'))
        
        # Load model if not already loaded
        if loaded_model is None:
            model = load_latest_model()
            if model is None:
                return jsonify({"error": "Model not available. Please train the model first."}), 503
        else:
            model = loaded_model
        
        # Prepare input data
        input_data = pd.DataFrame([[study_hours, sleep_hours]], 
                                  columns=['study_hours', 'sleep_hours'])
        
        # Make prediction
        prediction = model.predict(input_data)[0]
        prediction_proba = model.predict_proba(input_data)[0]
        
        # Determine result
        result = "Pass" if prediction == 1 else "Fail"
        confidence = float(prediction_proba[1]) if prediction == 1 else float(prediction_proba[0])
        
        # Store in MongoDB
        prediction_record = {
            "study_hours": study_hours,
            "sleep_hours": sleep_hours,
            "prediction": result,
            "confidence": round(confidence * 100, 2),
            "timestamp": datetime.now().isoformat()
        }
        predictions_collection.insert_one(prediction_record)
        
        return jsonify({
            "prediction": result,
            "confidence": round(confidence * 100, 2),
            "study_hours": study_hours,
            "sleep_hours": sleep_hours
        }), 200
        
    except ValueError as ve:
        return jsonify({"error": "Invalid input. Please provide valid numbers."}), 400
    except Exception as e:
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500

@app.route('/history')
def history():
    """Get prediction history"""
    predictions = list(predictions_collection.find({}, {"_id": 0}).sort("timestamp", -1).limit(50))
    return jsonify(predictions), 200

@app.route('/health')
def health():
    """Health check endpoint"""
    model_status = "loaded" if loaded_model is not None else "not_loaded"
    return jsonify({
        "status": "healthy",
        "model_status": model_status,
        "mlflow_uri": mlflow_uri
    }), 200

if __name__ == "__main__":
    # Wait for MLflow to be ready
    print("Waiting for MLflow server...")
    time.sleep(15)
    
    # Try to load model on startup
    load_latest_model()
    
    app.run(host="0.0.0.0", port=5000, debug=True)
