import uuid
from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)


def test_dashboard_summary(auth_headers):
    response = client.get("/dashboard/summary", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "total_sales" in data
    assert "total_revenue" in data


def test_dashboard_without_token():
    response = client.get("/dashboard/summary")
    assert response.status_code == 401

def _make_user_headers():
    email = f"other_{uuid.uuid4().hex[:8]}@example.com"
    password = "test-password"
    client.post("/auth/register", json={"email": email, "password": password, "full_name": "Other"})
    token = client.post("/auth/login", json={"email": email, "password": password}).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_dashboard_does_not_leak_other_users_data(auth_headers):
    # A kullanıcısı satış ekler
    client.post("/sales", json={"amount": 999.99}, headers=auth_headers)

    # B kullanıcısı kendi dashboard'una bakar
    other_headers = _make_user_headers()
    response = client.get("/dashboard/summary", headers=other_headers)

    assert response.status_code == 200
    data = response.json()
    assert data["total_sales"] == 0
    assert "total_users" not in data