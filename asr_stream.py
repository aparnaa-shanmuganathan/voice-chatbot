from faster_whisper import WhisperModel
import queue

model = WhisperModel("base", compute_type="int8")

def asr_worker(audio_queue, text_queue):
    buffer = []

    while True:
        chunk = audio_queue.get()
        buffer.append(chunk)

        if len(buffer) > 10:  # small window
            audio_data = b"".join(buffer)
            segments, _ = model.transcribe(audio_data)

            text = " ".join([s.text for s in segments])
            text_queue.put(text)

            buffer = []