import sounddevice as sd
import queue

audio_queue = queue.Queue()

def audio_callback(indata, frames, time, status):
    audio_queue.put(indata.copy())

def start_stream():
    stream = sd.InputStream(
        samplerate=16000,
        channels=1,
        callback=audio_callback
    )
    stream.start()