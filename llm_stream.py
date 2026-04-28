import requests
import json

def llm_worker(text_queue, llm_queue):
    while True:
        text = text_queue.get()

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "gemma:2b",
                "prompt": text,
                "stream": True
            },
            stream=True
        )

        full = ""
        for line in response.iter_lines():
            if line:
                data = json.loads(line)
                token = data.get("response", "")
                full += token

                # push partial sentences
                if "." in token:
                    llm_queue.put(full)
                    full = ""