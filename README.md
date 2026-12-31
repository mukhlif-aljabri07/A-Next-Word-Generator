# A Next-Word Generator

## What it does

This is a web API that generates text in the style of Alice in Wonderland.
The project.py can also be run from the terminal which takes a filename, a start word and a number from the command-line arguments, and generates that number of words.

## How to run it

### Commands

```
pip install -r requirements.txt
fastapi dev main.py
```
### Open this address.

```
http://127.0.0.1:8000/generate?word=alice&num=10
```
### JSON response.
```
{"result":"alice doubtfully as i almost anything would be no room again"}

```

### Run with Docker

the build command

```
docker build -t next-word .
```
the run command

```
docker run --rm -v data-volume:/Python-API/data -p 8000:8000 next-word
```

then open in your browser:

```
http://127.0.0.1:8000/generate?word=alice&num=10
```
if you would like to try every endpoint:

```
http://127.0.0.1:8000/docs
```

 `data-volume` volume keeps the saved requests, so they're still there after the container is removed.


## Endpoints

Both /generate versions take the same values:

- `word`: what the first word is. Required.

- `num`: how many. From 5 to 20, default 10. num=10 returns 11 words.

### GET /generate

Send the values in the address:

```
http://127.0.0.1:8000/generate?word=alice&num=10

```
### POST /generate

Send the values as JSON in the body. Use it when you have long or sensitive text that shouldn't be in an address:

```json
{"word":"alice","num":7}

```

### GET /popular

It returns a JSON object , its keys are `word` which is the most popular requested word ,`count` which indicates how many times this word was requested.

```json
{"word":"alice","count":4}
```
If there were no requests

```json
{"word":null,"count":0}
```

### Status codes

- `Status_code 404`: is when the route doesn't exist or a user choose a word that isn't in the story.  

- `Status_code 422` is when the user's input isn't valid.


## Files

- `project.py` has the main function and the other functions. It takes the user's command-line arguments and then prints a number of words.

- `main.py` has the API and routes , which takes the user's request and sends back a response.

- `alice_wonder_land.txt` The story's text file.

- `requirements.txt` Lists the required tools that needs to be matched in order for the project to run on a different machine.

- `test_main.py` testing the APIs.
 
- `test_project.py` testing the project file.

- `database.py` Creates the table and insert to it requests and execute queries.

## Functions

- `clean`: takes the whole text as one string, lowercases it, and then uses the `re` module to catch only the words, without punctuation and numbers. It returns a list of the extracted words that match the `re` pattern.

- `count`: takes the list of words and builds a dictionary. Its keys are the unique words, and each key's value is an inner dictionary containing the following words with their number of occurrences. The function returns the dictionary.

- `probabilities`: takes the dictionary returned by `count` and the start word specified by the user, and then checks if the word is in the dictionary. If not, it raises a `ValueError` for `main` to catch. Then it checks if the value of the word in the dictionary is `{}`. If yes, this means the word is never followed by anything, so it returns `{}`. Otherwise, it calculates the sum of the word's values and creates a new dictionary. Its keys are the inner dictionary's keys, and each value is the original value divided by the sum, so we get a probability for each key.

- `pick`: takes the dictionary returned by `probabilities`, extracts the names and values, and calls `random.choices` to pick a word. It then returns that word as a string.

- `generate`: takes the count dictionary, the start word and the `num_of_words` argument. It loops 
`num_of_words` times and checks if the return value of `probabilities` is `{}`. If it is, the loop breaks. If not, it calls `pick`, stores the returned word as the new start word, and returns a string.

## Design decisions

The functions are separate because each function does one job, only `pick` is random so the rest can be tested exactly, and `generate` uses `probabilities` every time.

I also changed my mind on whether the user should specify the number of words or whether it should be hard-coded in the program. I decided that, for flexibility, the user should specify it.

The tests use separate database , because the tests own requests should not be involved with the users requests.

## Limits and next steps

The model only looks at one previous word, so nearby words fit but the whole sentence wanders.

The next steps could be , letting the program look at more than one previous word. Accept a sentence as input. Deploy it.

## AI help

Claude helped me by explaining some terms, and sometimes found my bugs and suggested some lines. Claude also suggested the project idea and gave feedback on the design, including how to split the functions. It also corrected the spelling and grammar of this README. Claude helped me understanding what an API is ,what request and response are , what Status_codes are and what the difference between them , and how to work with Git and its commands, and explained how fixtures work.
