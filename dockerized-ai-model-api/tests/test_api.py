from fastapi.testclient import TestClient
from app.main import app, get_model_bundle
from train_model import train_and_save

client = TestClient(app)

def setup_module():
    train_and_save()
    get_model_bundle()

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["model_loaded"] is True

def test_prediction():
    response = client.post("/predict", json={
        "sepal_length": 5.1, "sepal_width": 3.5,
        "petal_length": 1.4, "petal_width": 0.2
    })
    assert response.status_code == 200
    body = response.json()
    assert body["species"] in {"setosa", "versicolor", "virginica"}
    assert len(body["probabilities"]) == 3

def test_rejects_invalid_measurement():
    response = client.post("/predict", json={
        "sepal_length": -1, "sepal_width": 3.5,
        "petal_length": 1.4, "petal_width": 0.2
    })
    assert response.status_code == 422
