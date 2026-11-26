import string
import re
from collections import Counter

def analyze_text(text):
    if not text.strip():
        print("No text to analyse.")
        return

    # Count characters including spaces
    characters = len(text)

    # Remove punctuation and convert to lowercase
    clean_text = text.translate(
        str.maketrans('', '', string.punctuation)
    ).lower()

    # Split text into words
    words = clean_text.split()

    # Count sentences
    sentences = re.split(r'[.!?]+', text.strip())
    sentences = [s for s in sentences if s.strip()]

    # Word frequency
    frequency = Counter(words)

    # Unique words
    unique_words = sorted(set(words))

    print("\n----- TEXT ANALYSIS -----")
    print("Words:", len(words))
    print("Characters (with spaces):", characters)
    print("Sentences:", len(sentences))
    print("Unique words:", len(unique_words))

    return frequency, unique_words


def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("File '" + filename + "' not found.")
        return None
    except OSError:
        print("Unable to read the file.")
        return None


def main():
    print("===== WORD COUNTER & TEXT ANALYZER =====")

    print("\n1. Enter text")
    print("2. Read from file")

    choice = input("Choose input option: ")

    if choice == "1":
        text = input("Enter your text: ")

    elif choice == "2":
        filename = input("Enter file name: ")
        text = read_file(filename)

        if text is None:
            return

    else:
        print("Invalid choice.")
        return

    result = analyze_text(text)

    if result is None:
        return

    frequency, unique_words = result

    print("\n----- MENU -----")
    print("1. Show text analysis")
    print("2. Show word frequency")

    option = input("Enter menu option: ")

    if option == "1":
        print("\nAnalysis completed successfully.")

    elif option == "2":
        print("\n----- WORD FREQUENCY -----")

        for word, count in frequency.most_common():
            print(word + ":", count)

        print("\nTop words:")

        for word, count in frequency.most_common(3):
            print(word + ":", count)

        print("\nUnique words:", len(unique_words))
        print("Words:", ", ".join(unique_words))

    else:
        print("Invalid menu option.")


if __name__ == "__main__":
    main()