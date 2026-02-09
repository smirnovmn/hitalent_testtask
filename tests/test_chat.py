from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_chat(create_chat):
    chat_id = create_chat["id"]
    response = client.get(f"/chats/{chat_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Новый чат"