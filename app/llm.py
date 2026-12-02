import requests
OLLAMA_URL = "http://localhost:11434/api/generate"   # Ollama runs a small web server on your laptop

def ask(prompt, model="llama3.1:8b", temperature=0.7, json_mode=False):
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": temperature, "num_ctx": 8192},
        }

    if json_mode:
        payload["format"]= "json"
        ...
    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()
    data = response.json()
    print("prompt tokens:", data.get("prompt_eval_count"), "| answer tokens:", data.get("eval_count"))
    return data["response"]

if __name__ == "__main__":
    print(ask("In two sentences, what is a literature review?"))