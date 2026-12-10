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

def test_create_sale_keeps_exact_amount(auth_headers):
    response = client.post(
        "/sales",
        json={"amount": 150.50},
        headers=auth_headers,
    )
    assert response.status_code == 200
    assert response.json()["amount"] == "150.50"


def test_create_sale_rejects_three_decimals(auth_headers):
    response = client.post(
        "/sales",
        json={"amount": 150.555},
        headers=auth_headers,
    )
    assert response.status_code == 422