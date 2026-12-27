
%%writefile README.md
# Campus Knowledge Assistant

**Student:** Aayushi Jain  
**Project Type:** Python Capstone Assignment  

## About the Project
Campus Knowledge Assistant is a simple menu-driven Python app that answers student questions using local text files in `knowledge_base/`. It supports multiple questions in one session, document summaries, conversation history saved to JSON, duplicate question tracking, and basic error handling.

This core version runs completely offline using keyword search and clearly labels outputs as `[SIMULATED RESPONSE]`.

## Folder Structure
- `main.py` — Main menu loop and user interaction
- `config.py` — App settings, fixed model tuple, and `show_config()`
- `knowledge_manager.py` — Loads `.txt` files, searches keywords, and summarizes documents
- `assistant_core.py` — Cleans prompts, identifies intent, estimates tokens, and builds responses
- `storage.py` — Saves/loads `conversation_history.json`, prints history, and counts unique/duplicate questions
- `knowledge_base/` — Sample files (`college_rules.txt`, `library_info.txt`, `exam_guidelines.txt`)
- `conversation_history.json` — Saved session history

## How to Run
1. Open Google Colab (or a terminal inside the project folder).
2. Make sure Python 3 is available (no extra packages needed).
3. Run:
   `python3 main.py`
4. Use menu options `1` through `6` to ask questions, summarize a file, view history, check config, view unique questions, or exit.

## Sample Questions Tested
| # | Input / Question | Expected Result |
|---|------------------|-----------------|
| 1 | `library books` | Returns matching lines from `library_info.txt` |
| 2 | `attendance` | Returns the 75% attendance rule from `college_rules.txt` |
| 3 | `passing marks` | Returns the 40 out of 100 rule from `exam_guidelines.txt` |
| 4 | `   ` (blank input) | Shows `[Error] Question cannot be blank.` |
| 5 | Menu `2` → `exam_guidelines.txt` | Displays a short summary and word count |
| 6 | Menu `2` → `missing.txt` | Displays `File 'missing.txt' not found.` without crashing |

## Where the 12 Python Topics Appear
1. **Variables** — `CONFIG`, `choice`, `question`, `documents`, `history`
2. **Data types** — `config.py` (`str`, `float` `0.7`, `int` `300`, `bool` `True`)
3. **Operators** — `assistant_core.py` (token estimate `len(text.split()) * 1.3`)
4. **`if` / `elif` / `else`** — `main.py` menu selection; `assistant_core.py` `identify_intent()`
5. **Loops** — `while True` in `main.py`; `for` loops in `config.py`, `knowledge_manager.py`, `storage.py`
6. **Functions** — `load_documents`, `search_documents`, `summarize_document`, `clean_prompt`, `calculate_token_usage`, `generate_response`, `save_conversation`, `display_chat_history`
7. **Strings** — `.strip()`, `.lower()`, `.split()`, f-string formatting
8. **Lists** — `matches`, `history`, `lines`
9. **Dictionaries** — `CONFIG`, `documents`, `request`, `response`
10. **Tuples & sets** — `SUPPORTED_MODELS` tuple in `config.py`; `seen = set()` in `storage.py`
11. **File handling** — Reading `.txt` files in `knowledge_manager.py`; reading/writing JSON in `storage.py`
12. **Exception handling** — `try`/`except` for `OSError` and `json.JSONDecodeError`, plus blank/invalid input checks

## Notes
- In the core version, answers are simulated keyword excerpts (no live API key is used).
- To upgrade to a real LLM later, store an API key in an environment variable or Colab Secrets and send the retrieved text as context.
