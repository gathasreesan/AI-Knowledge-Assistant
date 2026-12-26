import re
from document_manager import load_documents
STOP_WORDS = {
    "what", "is", "the", "a", "an",
    "of", "in", "to", "for", "and",
    "are", "how", "can", "i", "you",
    "me", "about", "it", "please",
    "my", "when", "where", "does",
    "do", "we", "our", "be", "on",
    "tell", "could", "would", "should",
    "policy", "long"
}
def clean_prompt(prompt):
    prompt = prompt.lower().strip()
    prompt = re.sub(r"[^\w\s]", "", prompt)
    return " ".join(prompt.split())

def extract_keywords(question):
    question = clean_prompt(question)

    synonyms = {
        "office hours": "working hours",
        "office timings": "working hours",
        "how long is the office": "working hours",
        "work timings": "working hours",
        "office time": "working hours",
        "vacation": "annual leave",
        "payday": "salary credited",
        "wages": "salary",
        "quit": "resignation",
        "medical coverage": "health insurance",
        "work from home": "remote work",
        "wfh": "remote work",
        "forgot password": "reset password",
        "tech support": "it support"
    }

    for phrase, replacement in synonyms.items():
        question = question.replace(phrase, replacement)

    words = re.findall(r"\b\w+\b", question)

    keywords = [
        word for word in words
        if word not in STOP_WORDS
    ]

    return keywords
from document_manager import search_documents


def calculate_token_usage(text):
    return len(text.split())


def generate_response(question):

    keywords = extract_keywords(question)

    if not keywords:
        return {
            "status": "error",
            "answer": "Please enter a meaningful question.",
            "source": None,
            "tokens_used": 0
        }

    results = search_documents(keywords)

    if not results:
        return {
            "status": "not_found",
            "answer": "Information not found in the knowledge base.",
            "source": None,
            "tokens_used": 0
        }

    best_match = results[0]

    answer = best_match["content"]

    return {
        "status": "success",
        "answer": answer,
        "source": best_match["source"],
        "tokens_used": calculate_token_usage(answer)
    }
def summarize_document(filename):
    documents = load_documents()

    if filename not in documents:
        return "Error: Document not found."

    content = documents[filename]
    sentences = content.splitlines()

    summary = "\n".join(sentences[:3])

    return summary