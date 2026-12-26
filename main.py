from fastapi import FastAPI, HTTPException, Query
from project import clean, count, generate
from typing import Annotated
from pydantic import BaseModel, Field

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


@app.get("/generate")
def generate_text(word: str, num: Annotated[int, Query(ge=5, le=20)] = 10):
    try:
        return {"result": generate(cn, word.lower(), num)}
    except ValueError:
        raise HTTPException(status_code=404, detail="word not found")


class Generate(BaseModel):
    word: str
    num: int = Field(default=10, ge=5, le=20)


@app.post("/generate")
def generate_text_post(gen: Generate):
    word = gen.word.lower()
    try:
        return {"result": generate(cn, word, gen.num)}
    except ValueError:
        raise HTTPException(status_code=404, detail="word not found")
