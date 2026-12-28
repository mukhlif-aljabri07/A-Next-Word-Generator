import sqlite3


def create_table():
    con = sqlite3.connect("requests.db")
    con.execute(
        "CREATE TABLE IF NOT EXISTS requests(id INTEGER PRIMARY KEY, word TEXT, num INTEGER) "
    )
    con.commit()
    con.close()


def save_requests(word, num):
    con = sqlite3.connect("requests.db")
    con.execute(
        "INSERT INTO requests(word,num) VALUES (?,?)",
        (
            word,
            num,
        ),
    )
    con.commit()
    con.close()
