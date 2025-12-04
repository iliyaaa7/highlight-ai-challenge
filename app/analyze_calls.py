import os
import re
from app.resolve_ai import classify

def normalize(text):
    return text.replace("ي","ی").replace("ك","ک").strip()

POS_WORDS = [
    "اوکی","باشه","حله","مرسی","ممنون","مشکلی نیست",
    "درسته","خوبه","بفرمایید","بله"
]

NEG_WORDS = [
    "نه","ممکنه","نمیخوام","اوه چقدر بد","مشکل","متوجه نشدم",
    "آدم زنگ بزنه","فعلا نه","دو ساعت دیگه"
]

USER_NEG = [
    "می‌خوام آدم زنگ بزنه","اوه چقدر بد","فعلا نه","بعدا تماس",
    "متوجه نشدم","چی گفتین"
]

AI_POS = [
    "دعوتتون", "مرحله مصاحبه", "رزومه تایید"
]

AI_NEG = [
    "متاسفانه"
]

def analyze(text):
    t = normalize(text)

    pos = sum(t.count(w) for w in POS_WORDS)
    neg = sum(t.count(w) for w in NEG_WORDS)
    user_neg = sum(t.count(w) for w in USER_NEG)
    ai_pos = sum(t.count(w) for w in AI_POS)
    ai_neg = sum(t.count(w) for w in AI_NEG)

    resolved = classify(t)

    score = 5
    score += pos * 0.5
    score -= neg * 0.5
    score -= user_neg * 1.0
    score += ai_pos * 0.3
    score -= ai_neg * 1.0

    score += 2 if resolved else -2
    score = max(0, min(10, score))

    summary = generate_summary_en(t)
    positives = extract_positives_en(t)
    issues = extract_negatives_en(t)

    return {
        "resolved": "YES" if resolved else "NO",
        "score": round(score, 2),
        "summary": summary,
        "positives": positives,
        "issues": issues
    }

def generate_summary_en(text):
    if "آدم زنگ بزنه" in text:
        return "The user was dissatisfied and requested a human agent instead of the AI."
    if "دو ساعت دیگه" in text:
        return "The user was not available and asked to postpone the call."
    if "اوکی" in text or "مشکلی نیست" in text or "همه چی اوکیه" in text:
        return "The conversation proceeded smoothly and the user accepted the next steps."
    return "The call exchanged basic information with a neutral outcome."

def extract_positives_en(text):
    pos = []
    if "اوکی" in text: pos.append("User accepted the request.")
    if "ممنون" in text or "مرسی" in text: pos.append("User expressed politeness.")
    if "دعوت" in text: pos.append("Interview invitation was delivered.")
    return pos

def extract_negatives_en(text):
    neg = []
    if "آدم زنگ بزنه" in text: neg.append("User requested a human agent.")
    if "اوه چقدر بد" in text: neg.append("User expressed dissatisfaction.")
    if "دو ساعت دیگه" in text: neg.append("User was unavailable at the requested time.")
    if "متوجه نشدم" in text: neg.append("User had trouble understanding the conversation.")
    return neg

def main():
    for file in os.listdir("./transcripts"):
        if file.endswith(".txt"):
            with open(f"./transcripts/{file}", "r", encoding="utf8") as f:
                text = f.read()

            print(f"\n=== Analysis for {file} ===")
            result = analyze(text)
            print(result)

if __name__ == "__main__":
    main()
