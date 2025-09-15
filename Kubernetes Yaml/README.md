# Flask + MongoDB Kubernetes Deployment

## Project Overview
This project deploys a Python Flask application connected to a MongoDB database on a Kubernetes cluster using Minikube. It includes autoscaling, persistent storage, resource limits, and secure database access.

## Setup Instructions

### 1. Start Minikube
```bash
minikube start
```

### 2. Apply Kubernetes Configurations
```bash
kubectl apply -f flask-deployment.yaml
kubectl apply -f mongodb-statefulset.yaml
kubectl apply -f services.yaml
kubectl apply -f pv-pvc.yaml
kubectl apply -f hpa.yaml
```

## DNS Resolution in Kubernetes
Kubernetes uses an internal DNS service to allow pods to communicate using service names. For example, the Flask app connects to MongoDB using:
```
mongodb://mongo_user:mongo_password@mongodb-service:27017/
```

## Resource Management
Each pod is configured with resource requests and limits:
```yaml
resources:
  requests:
    cpu: "200m"
    memory: "250Mi"
  limits:
    cpu: "500m"
    memory: "500Mi"
```
A ResourceQuota is also defined to cap total usage in the namespace.

## Design Choices
- StatefulSet for MongoDB
- Secrets for Authentication
- NodePort for Flask
- ClusterIP for MongoDB
- HPA for Flask

## Testing Scenarios
### Flask API
- GET /: Returns current time
- POST /data: Inserts JSON data into MongoDB
- GET /data: Retrieves all data

### Autoscaling
Simulate high CPU usage:
```bash
kubectl run -i --tty load-generator --image=busybox /bin/sh
while true; do wget -q -O- http://flask-service:5000/; done
```
Check scaling:
```bash
kubectl get hpa
kubectl get pods
```

## Docker Instructions
```bash
docker build -t flask-mongodb-app .
docker tag flask-mongodb-app yourusername/flask-mongodb-app:latest
docker push yourusername/flask-mongodb-app:latest
```
