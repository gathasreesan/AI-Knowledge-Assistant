import json

HISTORY_FILE = "conversation_history.json"


def load_conversation():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

            if not isinstance(history, list):
                raise ValueError("Invalid history format.")

            required = {"question", "answer", "source", "tokens_used"}

            for chat in history:
                if not isinstance(chat, dict):
                    raise ValueError("Invalid conversation.")

                if not required.issubset(chat):
                    raise ValueError("Incomplete conversation.")

                if not isinstance(chat["question"], str):
                    raise ValueError("Invalid question.")

            return history

    except FileNotFoundError:
        return []

    except (ValueError, OSError):
        print("Warning: Unable to load saved history.")
        return []


def save_conversation(history):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=4)

    except OSError:
        print("Error: Unable to save conversation.")