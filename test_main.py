from fastapi.testclient import TestClient
from main import app
from database import create_table
import database
import pytest


@pytest.fixture(autouse=True)
def use_test_db(monkeypatch, tmp_path):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    create_table()


client = TestClient(app)


def test_valid():
    response = client.get("/generate?word=rabbit")
    assert response.status_code == 200


def test_word_not_found():
    response = client.get("/generate?word=gutenberg")
    assert response.status_code == 404


def test_num_too_small():
    response = client.get("/generate?word=alice&num=1")
    assert response.status_code == 422


def test_num_too_big():
    response = client.get("/generate?word=alice&num=21")
    assert response.status_code == 422


def test_num_is_not_valid():
    response = client.get("/generate?word=rabbit&num=-3")
    assert response.status_code == 422


def test_num_is_max():
    response = client.get("/generate?word=rabbit&num=20")
    assert response.status_code == 200


def test_rabbit_first_word_length():
    response = client.get("/generate?word=rabbit&num=5")
    result = response.json()["result"].split()
    assert result[0] == "rabbit"
    result = len(result)
    assert result == 6


def test_rabbit_post():
    response = client.post("/generate", json={"word": "rabbit", "num": 5})
    assert response.status_code == 200
    data = response.json()
    words = data["result"].split()
    assert words[0] == "rabbit"
    result = len(words)
    assert result == 6


def test_gutenberg_post():
    response = client.post("/generate", json={"word": "gutenberg"})
    assert response.status_code == 404


def test_popular():
    client.get("/generate?word=alice")
    client.get("/generate?word=alice")
    response = client.get("/popular")
    data = response.json()
    assert data["word"] == "alice"
    assert data["count"] == 2
