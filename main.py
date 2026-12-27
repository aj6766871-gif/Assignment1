from config import CONFIG, show_config
from knowledge_manager import load_documents, summarize_document
from assistant_core import clean_prompt, generate_response, identify_intent
from storage import (
    load_conversation,
    save_conversation,
    display_chat_history,
    show_unique_questions,
)

def main():
    documents = load_documents()
    history = load_conversation()
    print(f"Welcome to {CONFIG['app_name']}!")
    print(f"Loaded {len(documents)} file(s): {', '.join(documents.keys())}")

    while True:
        print("\n=== MAIN MENU ===")
        print("1. Ask a question")
        print("2. Summarize a document")
        print("3. View conversation history")
        print("4. View application configuration")
        print("5. View unique questions")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            question = clean_prompt(input("Enter your question: "))
            if not question:
                print("[Error] Question cannot be blank.")
                continue

            intent = identify_intent(question)
            if intent == "history":
                display_chat_history(history)
                continue
            elif intent == "config":
                show_config()
                continue

            request = {
                "user_id": CONFIG["user_name"],
                "model": CONFIG["model_name"],
                "question": question,
                "temperature": CONFIG["temperature"],
            }
            response = generate_response(request, documents)
            print(f"\n[Status: {response['status']} | Source: {response['source']} | Est. Tokens: {response['tokens_used']}]")
            print(response["answer"])

            history.append({
                "question": question,
                "answer": response["answer"],
                "source": response["source"],
                "tokens_used": response["tokens_used"],
            })
            save_conversation(history)

        elif choice == "2":
            print("Available files:", ", ".join(documents.keys()))
            name = clean_prompt(input("Enter filename to summarize: "))
            result = summarize_document(name, documents)
            print(f"\n[Status: {result['status']}] {result['answer']}")

        elif choice == "3":
            display_chat_history(history)

        elif choice == "4":
            show_config()

        elif choice == "5":
            show_unique_questions(history)

        elif choice == "6":
            save_conversation(history)
            print("Conversation saved. Goodbye!")
            break

        else:
            print("[Error] Invalid choice. Please enter a number from 1 to 6.")

if __name__ == "__main__":
    main()
