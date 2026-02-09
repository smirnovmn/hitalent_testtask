from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_message(create_chat):
    new_chat_id = create_chat["id"]
    data = {"text": "Новое сообщение"}
    response = client.post(f"/chats/{new_chat_id}/messages/", json=data)
    assert response.status_code == 200
    assert response.json()["text"] == "Новое сообщение"

