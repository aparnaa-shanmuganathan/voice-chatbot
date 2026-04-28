import sounddevice as sd

def player_worker(audio_queue):
    while True:
        audio = audio_queue.get()
        sd.play(audio, samplerate=22050)
        sd.wait()