import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

def call_ollama(prompt: str):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]


def generate_response(prompt: str):
    return call_ollama(prompt)


def summarize_text(text: str):
    prompt = f"Summarize this:\n{text}"
    return call_ollama(prompt)


def chat_response(message: str):
    return call_ollama(message)