from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_read_main():
    response = client.get("/")
    assert response.status_code == 200


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200


def test_predict():
    test_data = {"feature1": 1.2, "feature2": 3.4, "feature3": 5.6}
    response = client.post("/predict", json=test_data)
    assert response.status_code == 200
