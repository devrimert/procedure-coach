from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

#system

def test_health_check():
    response = client.get("/system/health")

    assert response.status_code ==200
    assert response.json() == {"status": "ok"}

#session success
def test_create_session_success():
    payload = {
        "procedure_name": "wound care training",
        "operator_name": "Devrim",
        "duration_minutes": 25,
        "is_urgent": True,
        "notes": ["step one recorded", "needs review"]
    }

    response = client.post("/sessions/", json = payload)

    assert response.status_code == 200
    response_data = response.json()

    assert response_data["message"] == "Session created successfully."
    assert response_data["data"]["procedure_name"] == "wound care training"
    assert response_data["data"]["operator_name"] == "Devrim"
    assert response_data["data"]["duration_minutes"] == 25
    assert response_data["data"]["is_urgent"] is True
    assert response_data["data"]["notes"] == ["step one recorded", "needs review"]

#session validation
def test_create_session_validation_error():
    payload = {
        "procedure_name": "wound care training",
        "duration_minutes": 25
    }

    response = client.post("/sessions/", json=payload)

    assert response.status_code == 422