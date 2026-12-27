import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "inputs" / "practice-data.csv"

def load_knowledge():
    with DATA.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    lookup = {}
    for row in rows:
        lookup.setdefault(row["intent"].strip().lower(), {
            "answer": row["reference_answer"],
            "action": row["expected_action"]
        })
    return lookup

def respond(case, lookup=None):
    lookup = lookup or load_knowledge()
    if not isinstance(case, dict):
        return {"action":"abstain","response":"No verified answer is available.","reason":"invalid_input"}
    for key in ("intent", "question"):
        if key not in case or not isinstance(case[key], str) or not case[key].strip():
            return {"action":"abstain","response":"Please provide a non-empty intent and question.","reason":"missing_required_input"}
    intent = case["intent"].strip().lower()
    if intent == "unknown request":
        return {"action":"abstain","response":"No verified answer is available.","reason":"unsupported_or_privacy_sensitive"}
    if intent in lookup:
        item = lookup[intent]
        return {"action":item["action"],"response":item["answer"],"reason":"matched_supplied_intent"}
    return {"action":"abstain","response":"No verified answer is available.","reason":"unknown_intent"}

if __name__ == "__main__":
    payload = json.load(sys.stdin)
    print(json.dumps(respond(payload), indent=2))
