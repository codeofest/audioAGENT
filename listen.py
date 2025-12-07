import sounddevice as sd
from scipy.io.wavfile import write
import whisper



def listen():
    freq = 16000
    duration = 5
    print("🎤 Listening...")

    recording = sd.rec(int(duration * freq), samplerate=freq, channels=1)
    sd.wait()
    write("input.wav", freq, recording)

    model = whisper.load_model("tiny")
    result = model.transcribe("input.wav")

    text = result["text"].strip()
    print("You said:", text)
    return text
