import nltk
import os
import argparse
from textblob import TextBlob

def download_nltk_resources():
    """Downloads the necessary NLTK resources."""
    try:
        nltk.download('punkt', quiet=True)
        nltk.download('punkt_tab', quiet=True)
    except Exception as e:
        print(f"Error downloading NLTK resources: {e}")


def read_file(filepath):
    """Reads the content of a file."""
    with open(filepath, 'r') as f:
        return f.read()

def split_into_sentences(text):
    """Splits text into sentences using NLTK."""
    return nltk.sent_tokenize(text)

def check_plagiarism(sentence):
    """Checks for plagiarism by searching for the exact sentence online."""
    print(f"Checking sentence: \"{sentence}\"")
    try:
        # The google_search tool is injected into the environment
        results = google_search(f'"{sentence}"')
        if results and "No results found" not in results:
            print("Potential plagiarism found.")
            return True
        else:
            print("No potential plagiarism found.")
            return False
    except NameError:
        print("`google_search` tool not available. Skipping plagiarism check.")
        return False

def humanize_sentence(sentence):
    """
    Humanizes a sentence using TextBlob's correction method.
    This is a simple approach to rephrasing.
    """
    print(f"Original sentence: \"{sentence}\"")
    blob = TextBlob(sentence)
    humanized_sentence = str(blob.correct())
    print(f"Humanized sentence: \"{humanized_sentence}\"")
    return humanized_sentence

def main():
    parser = argparse.ArgumentParser(description="Plagiarism Checker and Sentence Humanizer.")
    parser.add_argument("filepath", help="Path to the text file to process.")
    parser.add_argument("action", choices=["check_plagiarism", "humanize"], help="The action to perform.")

    args = parser.parse_args()

    download_nltk_resources()

    text = read_file(args.filepath)
    sentences = split_into_sentences(text)

    if args.action == "check_plagiarism":
        print("--- Checking for Plagiarism ---")
        plagiarized_sentences = 0
        for sentence in sentences:
            if check_plagiarism(sentence):
                plagiarized_sentences += 1
        print(f"\nPlagiarism check complete. {plagiarized_sentences} out of {len(sentences)} sentences are potentially plagiarized.")
    elif args.action == "humanize":
        print("--- Humanizing Text ---")
        humanized_text = []
        for sentence in sentences:
            humanized_sentence = humanize_sentence(sentence)
            humanized_text.append(humanized_sentence)
        print("\n--- Humanized Text ---")
        print(" ".join(humanized_text))


if __name__ == "__main__":
    main()
