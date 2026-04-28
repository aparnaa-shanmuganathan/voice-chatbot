import numpy as np
import tempfile
from scipy.io.wavfile import write

def text_to_speech(text):
    # Placeholder tone (replace with Kokoro)
    fs = 22050
    duration = 1
    t = np.linspace(0, duration, int(fs * duration))
    audio = 0.2 * np.sin(2 * np.pi * 220 * t)

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    write(temp_file.name, fs, audio.astype(np.float32))

    return temp_file.name