from fastapi import FastAPI, HTTPException, Query
from project import clean, count, generate
from typing import Annotated
from pydantic import BaseModel, Field
from database import create_table, save_requests, most_popular
import logging
import psycopg

logger = logging.getLogger(__name__)
app = FastAPI()

with open("alice_wonder_land.txt", encoding="utf-8") as file:
    text = file.read()


def get_story(text):
    start_marker = (
        "*** START OF THE PROJECT GUTENBERG EBOOK ALICE'S ADVENTURES IN WONDERLAND ***"
    )

    start = text.find(start_marker)
    end = text.find(
        "*** END OF THE PROJECT GUTENBERG EBOOK ALICE'S ADVENTURES IN WONDERLAND ***"
    )
    if start == -1 or end == -1:
        raise ValueError("Check the start and end markers text.")

    return text[start + len(start_marker) : end]


story = get_story(text)
c = clean(story)
cn = count(c)
create_table()


def generate_helper(word, num):
    word = word.lower()
    try:
        result = {"result": generate(cn, word, num)}

    except ValueError:
        raise HTTPException(status_code=404, detail="Word not found.")
    try:
        save_requests(word, num)
    except psycopg.Error:
        logger.exception("Could not save the request")
    return result


@app.get("/generate")
def generate_text(word: str, num: Annotated[int, Query(ge=5, le=20)] = 10):
    return generate_helper(word, num)


class Generate(BaseModel):
    word: str
    num: int = Field(default=10, ge=5, le=20)


@app.post("/generate")
def generate_text_post(gen: Generate):
    return generate_helper(gen.word, gen.num)


@app.get("/popular")
def popular():
    row = most_popular()
    if row is None:
        return {"word": None, "count": 0}
    return {"word": row[0], "count": row[1]}
