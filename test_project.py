from project import clean, count, probabilities
import pytest


def test_clean():
    assert clean("The cat sat on the mat.The cat ran.") == [
        "the",
        "cat",
        "sat",
        "on",
        "the",
        "mat",
        "the",
        "cat",
        "ran",
    ]
    assert clean("The cat can't climb.") == ["the", "cat", "can't", "climb"]
    assert clean("The 'cat' name is Melly.") == ["the", "cat", "name", "is", "melly"]


def test_count():
    assert count(["the", "cat", "sat", "on", "the", "mat", "the", "cat", "ran"]) == {
        "the": {"cat": 2, "mat": 1},
        "cat": {"sat": 1, "ran": 1},
        "sat": {"on": 1},
        "on": {"the": 1},
        "mat": {"the": 1},
        "ran": {},
    }


def test_probabilities():
    assert probabilities(
        {
            "the": {"cat": 2, "mat": 1},
            "cat": {"sat": 1, "ran": 1},
            "sat": {"on": 1},
            "mat": {"the": 1},
            "ran": {},
        },
        "cat",
    ) == {"sat": 0.5, "ran": 0.5}
    assert (
        probabilities(
            {
                "the": {"cat": 2, "mat": 1},
                "cat": {"sat": 1, "ran": 1},
                "sat": {"on": 1},
                "mat": {"the": 1},
                "ran": {},
            },
            "ran",
        )
        == {}
    )
    with pytest.raises(ValueError):
        probabilities(
            {
                "the": {"cat": 2, "mat": 1},
                "cat": {"sat": 1, "ran": 1},
                "sat": {"on": 1},
                "mat": {"the": 1},
                "ran": {},
            },
            "dog",
        )
