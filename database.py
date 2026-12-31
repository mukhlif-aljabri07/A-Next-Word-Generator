import sqlite3
import os

os.makedirs("data", exist_ok=True)

DB_PATH = "data/requests.db"


def create_table():
    con = sqlite3.connect(DB_PATH)
    con.execute(
        "CREATE TABLE IF NOT EXISTS requests(id INTEGER PRIMARY KEY, word TEXT, num INTEGER) "
    )
    con.commit()
    con.close()


def save_requests(word, num):
    con = sqlite3.connect(DB_PATH)
    con.execute(
        "INSERT INTO requests(word,num) VALUES (?,?)",
        (
            word,
            num,
        ),
    )
    con.commit()
    con.close()


def most_popular():
    con = sqlite3.connect(DB_PATH)
    result = con.execute(
        "SELECT word, COUNT(*) FROM requests GROUP BY word ORDER BY COUNT(*) DESC LIMIT 1 "
    ).fetchone()
    con.close()
    return result
