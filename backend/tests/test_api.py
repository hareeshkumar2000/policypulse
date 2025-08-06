from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_scan_text():
    response = client.post("/scan", json={"text": "My SSN is 123-45-6789."})
    assert response.status_code == 200
    assert "scanId" in response.json()