from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_sale(auth_headers):
    response = client.post(
        "/sales",
        json={"amount": 100.0},
        headers=auth_headers,
    )
    assert response.status_code == 200
    
def test_create_sale_without_token():
    response = client.post("/sales", json={"amount": 100.0})
    assert response.status_code == 401