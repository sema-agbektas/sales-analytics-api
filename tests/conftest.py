import uuid

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.fixture
def test_user():
    """Her test için yeni, benzersiz bir kullanıcı oluşturur."""
    email = f"test_{uuid.uuid4().hex[:8]}@example.com"
    password = "test-password"
    client.post("/auth/register", json={"email": email, "password": password, "full_name": "Test User"})
    return {"email": email, "password": password}


@pytest.fixture
def auth_headers(test_user):
    """test_user ile giriş yapar, Authorization header'ını döndürür."""
    response = client.post("/auth/login", json=test_user)
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}