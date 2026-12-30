import requests
import re
from collections import Counter

print("==========================")
print("       SMARTWRITE AI")
print("==========================")

def summarizer(text):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    if len(sentences) <= 2:
        return text

    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    stop_words = {
        "the", "is", "am", "are", "was", "were",
        "a", "an", "and", "or", "to", "of",
        "in", "on", "for", "it", "this", "that"
    }

    useful_words = [w for w in words if w not in stop_words]
    frequency = Counter(useful_words)

    scored = []

    for sentence in sentences:
        sentence_words = re.findall(
            r'\b[a-zA-Z]+\b', sentence.lower()
        )

        score = sum(
            frequency[w] for w in sentence_words
        )

        scored.append((score, sentence))

    best = sorted(
        scored, reverse=True
    )[:2]

    selected = {sentence for score, sentence in best}

    return " ".join(
        sentence for sentence in sentences
        if sentence in selected
    )


def grammar_checker(text):

    url = "https://api.languagetool.org/v2/check"

    data = {
        "text": text,
        "language": "en-US"
    }

    response = requests.post(
        url, data=data, timeout=30
    )

    response.raise_for_status()

    result = response.json()

    matches = result.get("matches", [])

    corrected = text

    for match in reversed(matches):

        replacements = match.get("replacements", [])

        if replacements:
            start = match["offset"]
            end = start + match["length"]

            corrected = (
                corrected[:start]
                + replacements[0]["value"]
                + corrected[end:]
            )

    return corrected, matches


print("\n1. Text Summarizer")
print("2. Grammar Checker")

choice = input("\nChoose option: ")

if choice == "1":

    text = input("\nEnter your text: ")

    if text.strip():
        print("\nYour Summary:")
        print(summarizer(text))
    else:
        print("Please enter some text!")

elif choice == "2":

    text = input("\nEnter your text: ")

    if text.strip():

        try:
            corrected, matches = grammar_checker(text)

            print("\nOriginal Sentence:")
            print(text)

            print("\nCorrected Sentence:")
            print(corrected)

            print("\nGrammar mistakes found:", len(matches))

        except requests.exceptions.RequestException:
            print("\nInternet connection or API error!")
            print("Please try again.")

        except Exception as e:
            print("\nError:", e)

    else:
        print("Please enter some text!")

else:
    print("\nInvalid option!")
