import argparse
import sys
import re
import random


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("filename", help="A file to contains text")
    parser.add_argument("-s", "--start", required=True, type=str)
    parser.add_argument("-n", "--number", required=True, type=int)
    args = parser.parse_args()
    start = args.start.lower()
    try:
        with open(args.filename) as file:
            text = file.read()
    except FileNotFoundError:
        sys.exit("File does not exist.")
    words = clean(text)
    counts = count(words)
    try:
        probs = probabilities(counts, start)
    # if the word is not in the file
    except ValueError:
        sys.exit("The word is not in the specified file.")
    picked = pick(probs)
    print(generate(counts, start, args.number))


def clean(text):
    text = text.lower()
    find = re.findall(r"[a-z|a-z']+", text)
    words = [word.strip("'") for word in find]
    return words


def count(words):
    c = {}
    for i in range(len(words) - 1):
        if words[i] not in c:
            c[words[i]] = {words[i + 1]: 1}
        elif words[i + 1] in c[words[i]]:
            c[words[i]][words[i + 1]] += 1
        else:
            c[words[i]][words[i + 1]] = 1
    if words[-1] not in c:
        c[words[-1]] = {}
    return c


def probabilities(count, w):
    if w not in count:
        raise ValueError
    elif count[w] == {}:
        return {}
    elif count[w]:
        s = sum(count[w].values())
    prob_dict = {word: n / s for word, n in count[w].items()}
    return prob_dict


def pick(probs):
    names = list(probs.keys())
    values = list(probs.values())
    choice = random.choices(names, values)
    return "".join(choice)


def generate(count, s, num_of_words):
    list_of_words = [s]
    for _ in range(num_of_words):
        prob = probabilities(count, s)
        if prob == {}:
            break
        s = pick(prob)
        list_of_words.append(s)
        continue
    return " ".join(list_of_words)


if __name__ == "__main__":
    main()
