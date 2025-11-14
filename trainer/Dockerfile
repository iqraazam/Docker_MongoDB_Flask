FROM python:3.10-slim

WORKDIR /app

# Install dependencies
RUN pip install mlflow==2.14 pandas scikit-learn

# Copy training script
COPY train_model.py .

# Dataset will be mounted as volume from docker-compose

# Run training when container starts
CMD ["python", "train_model.py"]
