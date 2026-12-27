import os

def load_documents(folder="knowledge_base"):
    documents = {}
    if not os.path.exists(folder):
        print(f"[Error] Folder '{folder}' not found.")
        return documents

    for filename in sorted(os.listdir(folder)):
        if not filename.endswith(".txt"):
            continue
        path = os.path.join(folder, filename)
        try:
            with open(path, "r", encoding="utf-8") as file:
                documents[filename] = file.read()
        except OSError as e:
            print(f"[Error] Could not read {filename}: {e}")
    return documents

def search_documents(question, documents):
    words = question.lower().split()
    matches = []

    for filename, text in documents.items():
        for line in text.splitlines():
            if any(word in line.lower() for word in words if len(word) > 2):
                matches.append((filename, line.strip()))
    return matches

def summarize_document(filename, documents):
    if filename not in documents:
        return {"status": "error", "answer": f"File '{filename}' not found.", "source": "N/A"}

    text = documents[filename]
    word_count = len(text.split())
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    summary = "\n".join(f"- {line}" for line in lines[:4])
    return {
        "status": "success",
        "answer": f"[SIMULATED SUMMARY] '{filename}' has {word_count} words:\n{summary}",
        "source": filename,
    }
