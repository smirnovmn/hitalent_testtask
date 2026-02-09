import pytest
from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


@pytest.fixture
def create_chat():
    data = {"title": "Новый чат"}
    response = client.post("/chats/", json=data)
    return response.json()