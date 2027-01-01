import psycopg
import os

DATABASE_URL = os.environ["DATABASE_URL"]


def create_table():
    con = psycopg.connect(DATABASE_URL)
    con.execute(
        "CREATE TABLE IF NOT EXISTS requests(id SERIAL PRIMARY KEY, word TEXT, num INTEGER) "
    )
    con.commit()
    con.close()


def save_requests(word, num):
    con = psycopg.connect(DATABASE_URL)
    con.execute(
        "INSERT INTO requests(word,num) VALUES (%s,%s)",
        (
            word,
            num,
        ),
    )
    con.commit()
    con.close()


def most_popular():
    con = psycopg.connect(DATABASE_URL)
    result = con.execute(
        "SELECT word, COUNT(*) FROM requests GROUP BY word ORDER BY COUNT(*) DESC LIMIT 1 "
    ).fetchone()
    con.close()
    return result
