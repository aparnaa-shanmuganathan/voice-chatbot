import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def query_ollama(prompt, chat_history=None):
    if chat_history:
        context = "\n".join([f"{r}: {m}" for r, m in chat_history])
        prompt = context + "\nUser: " + prompt + "\nAssistant:"

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "gemma:2b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"].strip()