from TTS.api import TTS
import sounddevice as sd
import numpy as np

tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC")

def speak(text):
    # Generate audio array
    audio = tts.tts(text)

    # Convert to numpy float32
    audio = np.array(audio, dtype=np.float32)

    # Play audio
    sd.play(audio, samplerate=22050)
    sd.wait()
