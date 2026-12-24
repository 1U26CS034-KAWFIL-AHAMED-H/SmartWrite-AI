
print("======================")
print("     SMARTWRITE AI")
print("======================")

print("1. Text Summarizer")
print("2. Grammar Checker")

choice = input("Choose option: ")

text = input("Enter your text: ")

if choice == "1":

    words = text.split()
    summary = " ".join(words[:10])

    print("\nYour Summary:")
    print(summary)

elif choice == "2":

    if text.lower() == "i is happy":
        corrected = "I am happy"

    elif text.lower() == "he go to school":
        corrected = "He goes to school"

    elif text.lower() == "she are good":
        corrected = "She is good"

    else:
        corrected = text

    print("\nCorrected Sentence:")
    print(corrected)

else:
    print("Invalid option")
