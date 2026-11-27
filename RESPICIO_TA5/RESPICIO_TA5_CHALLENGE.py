import re
import nltk
from nltk.corpus import opinion_lexicon

nltk.download("opinion_lexicon", quiet=True)

happy_dataset = set(opinion_lexicon.positive())
sad_dataset = set(opinion_lexicon.negative())

def number_happy(sentence):
    words = re.findall(r"[a-zA-Z]+", sentence.lower())
    return sum(1 for word in words if word in happy_dataset)

def number_sad(sentence):
    words = re.findall(r"[a-zA-Z]+", sentence.lower())
    return sum(1 for word in words if word in sad_dataset)

while True:
    sentence = input("Enter a sentence: ")
    if sentence.strip().lower() == "exit":
        break

    happy_level = number_happy(sentence)
    sad_level = number_sad(sentence)

    print(f"Number of happy words: {happy_level}")
    print(f"Number of sad words: {sad_level}")

    if happy_level > sad_level:
        print("Analysis: Positive (The tone of the sentence is happy.)\n")
    elif sad_level > happy_level:
        print("Analysis: Negative (The tone of the sentence is sad.)\n")
    else:
        print("Analysis: Neutral (The tone of the sentence is neutral.)\n")