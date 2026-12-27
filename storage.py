import json
import os

HISTORY_FILE = "conversation_history.json"

def save_conversation(history, filepath=HISTORY_FILE):
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)

def load_conversation(filepath=HISTORY_FILE):
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("[Warning] Saved history was unreadable. Starting fresh.")
        return []

def display_chat_history(history):
    if not history:
        print("\nNo conversation history yet.")
        return
    print(f"\n--- Conversation History ({len(history)} questions) ---")
    for i, item in enumerate(history, start=1):
        print(f"{i}. Q: {item['question']}")
        print(f"   Source: {item['source']} | Tokens (est.): {item['tokens_used']}")
        print(f"   A: {item['answer']}")

def show_unique_questions(history):
    seen = set()
    duplicates = 0
    for item in history:
        norm = " ".join(item["question"].lower().strip().split())
        if norm in seen:
            duplicates += 1
        else:
            seen.add(norm)
    print("\n--- Unique Questions ---")
    print(f"Total questions     : {len(history)}")
    print(f"Unique questions    : {len(seen)}")
    print(f"Duplicate questions : {duplicates}")
