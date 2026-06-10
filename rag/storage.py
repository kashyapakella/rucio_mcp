
from datetime import datetime
import json

FILE = "storage.jsonl"


def log_entry(question, attempts, result, fix, success):
    """
    Store a question, the attempts made, the result,
    any fix applied, and whether the solution succeeded.
    """

    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "question": question,
        "attempts": attempts,
        "result": result,
        "fix": fix,
        "success": success
    }

    with open(FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")


def read_store():
    """
    Read all entries from the knowledge store.
    """

    try:
        with open(FILE, "r") as f:
            return [json.loads(line) for line in f]

    except FileNotFoundError:
        return []


def print_store():
    """
    Print all stored entries in a readable format.
    """

    data = read_store()

    if not data:
        print("Knowledge store is empty.")
        return

    for i, entry in enumerate(data, start=1):
        print(f"\n---- Entry {i} ----")

        for key, value in entry.items():
            print(f"{key}: {value}")


def search_store(keyword):
    """
    Search for entries containing a keyword in the question.
    """

    data = read_store()

    matches = [
        entry
        for entry in data
        if keyword.lower() in entry["question"].lower()
    ]

    return matches

def record_interaction(question, tool_name, result, success):
    log_entry(
        
        question=question,
        attempts=f"Used {tool_name}",
        result=result,
        fix="N/A",
        success=success
    )
    print("LOGGING CALLED:", question)


if __name__ == "__main__":
    print_store()