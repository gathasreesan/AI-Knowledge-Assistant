from memory import load_conversation, save_conversation
from config import APP_NAME, config
from assistant import (
    clean_prompt,
    generate_response,
    summarize_document,
    calculate_token_usage
)

chat_history = (
    load_conversation()
    if config["memory_enabled"]
    else []
)

unique_questions = {
    clean_prompt(chat["question"])
    for chat in chat_history
}

duplicate_count = len(chat_history) - len(unique_questions)

print("\n" + APP_NAME)
print("Welcome,", config["user_name"])
print("Model:", config["model"])
print("Temperature:", config["temperature"])
print("Max tokens:", config["max_tokens"])
print("Memory:", config["memory_enabled"])


def process_question(question):

    cleaned = clean_prompt(question)

    # Identify summarization intent
    if "summarize" in cleaned or "summary" in cleaned:

        if "hr" in cleaned or "leave" in cleaned:
            filename = "HR_Policy.txt"

        elif "project" in cleaned:
            filename = "Project_Guidelines.txt"

        elif "it" in cleaned.split() or "technical" in cleaned:
            filename = "IT_FAQ.txt"

        else:
            return {
                "status": "error",
                "answer": "Please specify HR, project or IT policies.",
                "source": None,
                "tokens_used": 0
            }

        answer = summarize_document(filename)

        if answer.startswith("Error:"):
            return {
                "status": "error",
                "answer": answer,
                "source": None,
                "tokens_used": 0
            }

        return {
            "status": "success",
            "answer": answer,
            "source": filename,
            "tokens_used": calculate_token_usage(answer)
        }

    # Normal question answering
    else:
        return generate_response(question)


def display_chat_history():

    if not chat_history:
        print("\nNo conversation history.")
    else:
        for chat in chat_history:
            print("\nYou:", chat["question"])
            print("Assistant:", chat["answer"])

    print("\nTotal recorded questions:", len(chat_history))
    print("Unique questions:", len(unique_questions))
    print("Duplicate questions:", duplicate_count)


while True:

    print("\n1. Chat with assistant")
    print("2. View conversation history")
    print("3. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":

        print("\nType 'back' to return to the menu.")

        while True:

            question = input("\nYou: ")
            cleaned = clean_prompt(question)

            if cleaned == "back":
                break

            if not cleaned:
                print("Assistant: Please enter a question.")
                continue

            # Duplicate detection
            if cleaned in unique_questions:
                duplicate_count += 1
            else:
                unique_questions.add(cleaned)

            # Structured request
            request = {
                "user_id": config["user_name"],
                "model": config["model"],
                "question": question,
                "settings": config.copy()
            }

            response = process_question(request["question"])

            print("\nAssistant (simulated):", response["answer"])

            if response["status"] == "success":
                print("Source:", response["source"])

            # Store conversation
            if config["memory_enabled"]:
                chat_history.append({
                    "question": question,
                    "answer": response["answer"],
                    "source": response["source"],
                    "tokens_used": response["tokens_used"]
                })
            save_conversation(chat_history)

    elif choice == "2":

        display_chat_history()

    elif choice == "3":

        print("Goodbye!")
        break

    else:

        print("Invalid choice. Please try again.")