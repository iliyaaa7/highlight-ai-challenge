import os
import re

def normalize(text):
    text = text.replace("ي", "ی").replace("ك", "ک")
    text = text.replace("\n", " ")
    return text.strip()

STRONG_NEG = [
    r"آدم زنگ بزنه",
    r"اوه چقدر بد",
    r"نه ممکنه",
    r"فعلا نه",
    r"بعدا تماس",
    r"دو ساعت دیگه",
    r"بدم اومد",
    r"نمی خوام",
    r"نمیخوام",
    r"این چه وضعی",
    r"بی خیال",
    r"قطع شد",
]

NEG_PATTERNS = [
    r"متوجه نشدم",
    r"چی گفتین",
    r"ناراحت",
    r"مشکل",
    r"نمیفهمم",
]

POS_PATTERNS = [
    r"اوکی",
    r"باشه",
    r"حله",
    r"مشکلی نیست",
    r"همه چی اوکیه",
    r"مرسی",
    r"ممنون",
    r"خداحافظ",
    r"در تماس",
]

def classify(text):
    text = normalize(text)

    for pattern in STRONG_NEG:
        if re.search(pattern, text):
            return False

    end_part = text[int(len(text) * 0.6):]

    pos_score = sum(bool(re.search(p, end_part)) for p in POS_PATTERNS)
    neg_score = sum(bool(re.search(p, end_part)) for p in NEG_PATTERNS)

    if neg_score > pos_score:
        return False
    if pos_score > neg_score:
        return True

    return False  

def main():
    transcripts_folder = "./transcripts"

    for file in os.listdir(transcripts_folder):
        if file.endswith(".txt"):
            with open(os.path.join(transcripts_folder, file), "r", encoding="utf8") as f:
                text = f.read()

            result = classify(text)
            print(f"{file}: Resolved = {'YES' if result else 'NO'}")

if __name__ == "__main__":
    main()
