import os
import whisper

model = whisper.load_model("medium")

def transcribe_audio(path):
    print(f"Transcribing: {path}")
    result = model.transcribe(path, fp16=False)
    return result["text"]

def transcribe_session(folder_path, output_file):
    transcripts = []

    for filename in sorted(os.listdir(folder_path)):
        if filename.endswith(".wav"):
            full_path = os.path.join(folder_path, filename)
            text = transcribe_audio(full_path)
            transcripts.append(f"### {filename}\n{text}\n")

    with open(output_file, "w", encoding="utf8") as f:
        f.write("\n".join(transcripts))

def main():
    sessions = {
        "session_1": "./hl_challenge/session_1_clean",
        "session_2": "./hl_challenge/session_2_clean",
        "session_3": "./hl_challenge/session_3_clean",
    }

    os.makedirs("transcripts", exist_ok=True)

    for name, folder in sessions.items():
        print(f"\n=== Processing {name} ===")
        out_path = f"./transcripts/{name}.txt"
        transcribe_session(folder, out_path)
        print(f"Saved transcript to {out_path}")

if __name__ == "__main__":
    main()
