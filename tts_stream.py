def tts_worker(llm_queue, audio_queue):
    while True:
        text_chunk = llm_queue.get()

        audio = kokoro_generate(text_chunk)  # your real TTS
        audio_queue.put(audio)