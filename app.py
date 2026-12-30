import re
import difflib
from collections import Counter
from spellchecker import SpellChecker

spell = SpellChecker()
ALL_WORDS = list(spell.word_frequency.dictionary.keys())

def summarizer(text):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    if len(sentences) <= 2:
        return text
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    stop_words = {"the","is","am","are","was","were","a","an","and","or","to","of","in","on","for","it","this","that"}
    freq = Counter([w for w in words if w not in stop_words])
    scored = [(sum(freq[w] for w in re.findall(r'\b[a-zA-Z]+\b', s.lower())), s) for s in sentences]
    best = {s for score, s in sorted(scored, reverse=True)[:2]}
    return " ".join(s for s in sentences if s in best)

def best_word(word):
    # schoooool -> school, happyyyy -> happy
    short = re.sub(r'(.)\1{2,}', r'\1\1', word)
    if short in spell:
        return short
    corrected = spell.correction(short)
    if corrected and corrected != short:
        return corrected
    # Thappu adhigama irundhalum pakkathula irukura word kandupudikum
    close = difflib.get_close_matches(short, ALL_WORDS, n=5, cutoff=0.55)
    if close:
        return max(close, key=lambda w: spell.word_frequency[w])
    return word

def spell_checker(text):
    common = {"te":"to","nd":"and","wid":"with","frm":"from","becoz":"because","plz":"please","u":"you","ur":"your"}
    def fix(m):
        word = m.group(0)
        if "'" in word:
            return word
        lower = word.lower()
        if lower in common:
            corrected = common[lower]
        elif lower in spell:
            return word
        else:
            corrected = best_word(lower)
        return corrected.capitalize() if word[0].isupper() else corrected
    text = re.sub(r"\b[a-zA-Z]+(?:'[a-zA-Z]+)?\b", fix, text)
    text = re.sub(r'\bi\s+(is|are)\b', 'I am', text, flags=re.IGNORECASE)
    text = re.sub(r'\bi\b', 'I', text)
    return text

while True:
    print("\n==========================")
    print("       SMARTWRITE AI")
    print("==========================")
    print("1. Text Summarizer")
    print("2. Spelling Checker")
    print("3. Exit")
    choice = input("\nChoose option: ")
    if choice == "1":
        text = input("\nEnter your text: ")
        print("\nYour Summary:\n" + summarizer(text) if text.strip() else "Please enter some text!")
    elif choice == "2":
        text = input("\nEnter your text: ")
        if text.strip():
            print("\nOriginal Sentence:\n" + text)
            print("\nCorrected Sentence:\n" + spell_checker(text))
        else:
            print("Please enter some text!")
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("\nInvalid option!")
