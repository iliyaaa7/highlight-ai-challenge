import os
import numpy as np
from pydub import AudioSegment, effects
import noisereduce as nr
from scipy.io import wavfile

def preprocess_audio(input_path, output_path):
    audio = AudioSegment.from_file(input_path)

    audio = audio.set_channels(1)

    audio = effects.normalize(audio)

    audio = audio.high_pass_filter(120)

    audio = audio.low_pass_filter(4000)

    temp_path = output_path + "_temp.wav"
    audio.export(temp_path, format="wav")

    rate, data = wavfile.read(temp_path)
    reduced_noise = nr.reduce_noise(y=data, sr=rate)

    wavfile.write(output_path, rate, reduced_noise.astype(np.int16))

    os.remove(temp_path)

def preprocess_folder(folder):
    clean_folder = folder + "_clean"
    os.makedirs(clean_folder, exist_ok=True)

    for filename in sorted(os.listdir(folder)):
        if filename.endswith(".wav"):
            inp = os.path.join(folder, filename)
            out = os.path.join(clean_folder, filename)
            print(f"Cleaning {filename}...")
            preprocess_audio(inp, out)

    print("Finished cleaning:", clean_folder)
    return clean_folder


if __name__ == "__main__":
    folders = [
        "./hl_challenge/session_1",
        "./hl_challenge/session_2",
        "./hl_challenge/session_3",
    ]

    for f in folders:
        preprocess_folder(f)
