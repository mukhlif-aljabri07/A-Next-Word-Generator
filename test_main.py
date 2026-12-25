from fastapi.testclient import TestClient
from main import app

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
