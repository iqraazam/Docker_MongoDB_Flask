import os
import pandas as pd
import mlflow
import mlflow.sklearn
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import time

# Wait for MLflow server to be ready
print("Waiting for MLflow server to be ready...")
time.sleep(10)

# Set MLflow tracking URI
mlflow_uri = os.environ.get("MLFLOW_TRACKING_URI", "http://mlflow:5000")
mlflow.set_tracking_uri(mlflow_uri)

# Set experiment name
mlflow.set_experiment("Student_Pass_Fail_Prediction")

print("Loading dataset...")
# Load the student performance data
df = pd.read_csv("student_performance.csv")

print(f"Dataset loaded with {len(df)} records")
print(df.head())

# Features and target
X = df[['study_hours', 'sleep_hours']]
y = df['passed']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nStarting MLflow run...")

# Start MLflow run
with mlflow.start_run(run_name="LogisticRegression_Training") as run:
    # Define model parameters
    params = {
        "solver": "liblinear",
        "random_state": 42,
        "max_iter": 200
    }
    
    # Log parameters
    mlflow.log_params(params)
    
    print("Training model...")
    # Train model
    model = LogisticRegression(**params)
    model.fit(X_train, y_train)
    
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"\nModel Accuracy: {accuracy:.4f}")
    
    # Log metrics
    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_metric("train_size", len(X_train))
    mlflow.log_metric("test_size", len(X_test))
    
    # Log confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    print("\nConfusion Matrix:")
    print(cm)
    
    # Log classification report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    # Log model
    print("\nLogging model to MLflow...")
    mlflow.sklearn.log_model(
        model,
        "model",
        registered_model_name="StudentPassFailModel"
    )
    
    print(f"\nRun ID: {run.info.run_id}")
    print(f"Model logged successfully!")
    print(f"MLflow UI: {mlflow_uri}")

print("\n✅ Training completed successfully!")
