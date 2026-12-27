from knowledge_manager import search_documents

def clean_prompt(prompt):
    # Remove extra spaces at start, end, and inside
    return " ".join(prompt.strip().split())

def calculate_token_usage(text):
    # Rough estimate: 1 word ≈ 1.3 tokens
    return round(len(text.split()) * 1.3)

def identify_intent(prompt):
    lower = prompt.lower()
    if "summarize" in lower or "summary" in lower:
        return "summary"
    elif "history" in lower:
        return "history"
    elif "config" in lower:
        return "config"
    else:
        return "search"

def generate_response(request, documents):
    question = request["question"]
    matches = search_documents(question, documents)

    if not matches:
        return {
            "status": "no_match",
            "answer": "[SIMULATED RESPONSE] Sorry, no matching info found in your documents.",
            "source": "None",
            "tokens_used": calculate_token_usage(question),
        }

    # Combine top 2 matching lines and their source filenames
    sources = list(dict.fromkeys(src for src, _ in matches[:2]))
    answer_lines = [f"[{src}] {line}" for src, line in matches[:2]]
    answer = "[SIMULATED RESPONSE]\n" + "\n".join(answer_lines)

    return {
        "status": "success",
        "answer": answer,
        "source": ", ".join(sources),
        "tokens_used": calculate_token_usage(question + " " + answer),
    }
