import os
import json
from app.analyze_calls import analyze

def decide_action(result):
    resolved = result["resolved"]
    score = result["score"]
    issues = result["issues"]
    summary = result["summary"]

    if any("human" in i.lower() for i in issues):
        return {
            "action": "handover_to_human",
            "reason": "User explicitly requested a human agent.",
            "summary": summary
        }

    if any("unavailable" in i.lower() for i in issues):
        return {
            "action": "retry_later",
            "reason": "User was not available at the requested time.",
            "summary": summary
        }

    if resolved == "YES" and score >= 7:
        return {
            "action": "schedule_interview",
            "reason": "User accepted the next steps and the call was successful.",
            "summary": summary
        }

    if 4 <= score < 7:
        return {
            "action": "follow_up",
            "reason": "Conversation was partially successful but needs a follow-up.",
            "summary": summary
        }

    return {
        "action": "end_flow",
        "reason": "Conversation failed and no further steps are recommended.",
        "summary": summary
    }


def main():
    folder = "./transcripts"

    for file in os.listdir(folder):
        if file.endswith(".txt"):

            with open(f"{folder}/{file}", "r", encoding="utf8") as f:
                text = f.read()

            result = analyze(text)
            action = decide_action(result)

            print(f"\n=== Recommended Action for {file} ===")
            print(json.dumps(action, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    main()
