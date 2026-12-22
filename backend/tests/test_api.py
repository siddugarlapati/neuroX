import os
import tempfile
from pathlib import Path

# Isolated data and key; never call the real model.
_db = tempfile.TemporaryDirectory()
os.environ["DATABASE_URL"] = f"sqlite:///{Path(_db.name) / 'test.db'}"
os.environ["NEUROX_API_KEY"] = "test-only-key-" + "x" * 40
os.environ["NEUROX_USER_ID"] = "1"

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from app import app
from services.llm_service import LLMService
from database.db import SessionLocal
from database.models import Conversation

HEADERS = {"X-API-Key": os.environ["NEUROX_API_KEY"]}

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c

def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/ready").status_code == 200

@pytest.mark.parametrize("path", ["/goals", "/tasks", "/memory"])
def test_access_controls(client, path):
    assert client.get(path, params={"user_id": 1}).status_code == 401
    assert client.get(path, params={"user_id": 2}, headers=HEADERS).status_code == 403
    assert client.get(path, params={"user_id": 1}, headers=HEADERS).status_code == 200

def test_goal_crud(client):
    target = "/goals"
    created = client.post(target, params={"user_id": 1}, headers=HEADERS,
                          json={"title": "Ship a feature", "priority": "high"})
    assert created.status_code == 200, created.text
    row = created.json()
    item = f"{target}/{row['id']}"
    assert client.put(item, params={"user_id": 1}, headers=HEADERS, json={"status":"nonsense"}).status_code == 422
    assert client.put(item, params={"user_id": 1}, headers=HEADERS, json={"title":None}).status_code == 422
    assert client.put(item, params={"user_id": 1}, headers=HEADERS, json={"status":"completed"}).json()["status"] == "completed"
    assert client.delete(item, params={"user_id": 1}, headers=HEADERS).status_code == 200
    assert client.delete(item, params={"user_id": 1}, headers=HEADERS).status_code == 404

def test_task_crud(client):
    r = client.post("/tasks", params={"user_id": 1}, headers=HEADERS, json={"title":"Write tests"})
    assert r.status_code == 200
    path = f"/tasks/{r.json()['id']}"
    assert client.put(path, params={"user_id": 1}, headers=HEADERS, json={"status":"completed"}).json()["status"] == "completed"
    assert client.delete(path, params={"user_id": 1}, headers=HEADERS).status_code == 200

def test_memory_crud(client):
    r = client.post("/memory",params={"user_id":1},headers=HEADERS,json={"memory_type":"semantic","content":"Example"})
    assert r.status_code == 200
    path=f"/memory/{r.json()['id']}"
    assert client.put(path,params={"user_id":1},headers=HEADERS,json={"content":"Updated"}).json()["content"] == "Updated"
    assert client.delete(path,params={"user_id":1},headers=HEADERS).status_code == 200

def test_chat_and_reflection(client, monkeypatch):
    async def fake(self, prompt):
        return "Mocked model response"
    monkeypatch.setattr(LLMService, "generate_response", fake)
    assert client.post("/chat", headers=HEADERS,json={"user_id":2,"message":"Hi"}).status_code == 403
    assert client.post("/chat", headers=HEADERS,json={"user_id":1,"message":""}).status_code == 422
    assert client.post("/chat", headers=HEADERS,json={"user_id":1,"message":"Hello"}).json()["response"]=="Mocked model response"
    assert client.post("/reflections/generate", headers=HEADERS,json={"user_id":1}).json()["content"]=="Mocked model response"

def test_provider_failure_does_not_save_exchange(client, monkeypatch):
    async def fake(self, prompt):
        raise HTTPException(status_code=503, detail="Model service unavailable")
    monkeypatch.setattr(LLMService, "generate_response", fake)
    with SessionLocal() as db:
        before=db.query(Conversation).count()
    assert client.post("/chat",headers=HEADERS,json={"user_id":1,"message":"Failure"}).status_code==503
    with SessionLocal() as db:
        assert db.query(Conversation).count()==before
