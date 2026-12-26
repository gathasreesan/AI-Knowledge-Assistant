import os
import re
KNOWLEDGE_FOLDER = "knowledge_base"


def load_documents():
    documents = {}

    try:
        for filename in os.listdir(KNOWLEDGE_FOLDER):

            filepath = os.path.join(
                KNOWLEDGE_FOLDER, filename
            )

            if not os.path.isfile(filepath):
                continue

            if not filename.lower().endswith(".txt"):
                print("Unsupported file skipped:", filename)
                continue

            try:
                with open(filepath, "r", encoding="utf-8") as file:
                    documents[filename] = file.read()

            except (OSError, UnicodeError):
                print("Unable to read:", filename)

    except FileNotFoundError:
        print("Error: Knowledge folder not found.")

    except OSError:
        print("Error: Unable to access knowledge folder.")

    return documents
def count_words(text):
    return len(text.split())
def search_documents(keywords):
    documents = load_documents()
    results = []

    if isinstance(keywords, str):
        keywords = [keywords]

    keywords = set(word.lower() for word in keywords)

    if not keywords:
        return results

    for filename, content in documents.items():

        for line in content.splitlines():

            line_words = set(
                re.findall(r"\b\w+\b", line.lower())
            )

            matched_words = keywords.intersection(line_words)

            score = len(matched_words)

            relevance = score / len(keywords)

            if relevance >= 0.6:
                results.append({
                    "source": filename,
                    "content": line,
                    "score": score,
                    "relevance": relevance
                })

    results.sort(
        key=lambda item: item["relevance"],
        reverse=True
    )

    return results
