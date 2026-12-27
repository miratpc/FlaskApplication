# Bookstore App: Flask + MongoDB on Kubernetes

A bookstore management app with full CRUD, built with Flask and MongoDB, containerized with Docker and deployed on Kubernetes.

```mermaid
flowchart LR
    U[Browser] --> FS[flask-service<br/>NodePort]
    FS --> F[Flask Deployment]
    F -->|mongo-service:27017| M[(MongoDB StatefulSet)]
    M --- V[1Gi persistent volume]
    C[ConfigMap: MONGODB_URI] -.-> F
    S[Secret: SECRET_KEY] -.-> F
```

## Tech stack

Python, Flask, Flask-WTF, PyMongo, MongoDB, Docker, Kubernetes, Bootstrap

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | Creates the Flask app and the MongoDB connection |
| `routes.py` | List, view, add, edit and delete pages |
| `model.py`, `forms.py` | Book model and validated forms with CSRF protection |
| `Dockerfile` | Container image, served with Gunicorn |
| `mongo-statefulset.yaml`, `mongo-service.yaml` | MongoDB with persistent storage and a stable DNS name |
| `app-deployment.yaml`, `flask-service.yaml` | The Flask app and its external access |
| `flask-app-configmap.yaml` | Connection string |

## Run on Kubernetes (Minikube)

```bash
minikube start
minikube image build -t ain-project:latest .

kubectl create secret generic flask-app-secret --from-literal=SECRET_KEY="choose-a-long-random-value"
kubectl apply -f mongo-service.yaml -f mongo-statefulset.yaml
kubectl apply -f flask-app-configmap.yaml -f app-deployment.yaml -f flask-service.yaml

minikube service flask-service
```

## Run locally

Requires a MongoDB instance on `localhost:27017`, or set `MONGODB_URI`.

```bash
pip install -r requirements.txt
flask run
```

## Configuration

| Variable | Default |
| --- | --- |
| `MONGODB_URI` | `mongodb://localhost:27017/` |
| `SECRET_KEY` | Development-only value; always set it when deploying |
