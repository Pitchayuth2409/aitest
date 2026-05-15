import os
import requests
from typing import List, Dict


class LLMError(Exception):
    pass


# Where is the Llama server (Ollama)?
# - If running on this machine: http://localhost:11434
# - If running on another machine: http://<SERVER_IP>:11434
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")  # or "llama3.1:8b"


def call_llm(
    messages: List[Dict[str, str]],
    temperature: float = 0.2,
) -> str:
    """
    Call Llama 3.1 via Ollama's /api/chat endpoint.

    messages = [
      {"role": "system", "content": "..."},
      {"role": "user", "content": "..."}
    ]
    """
    url = f"{OLLAMA_BASE_URL.rstrip('/')}/api/chat"

    payload = {
        "model": OLLAMA_MODEL,
        "messages": messages,
        "temperature": temperature,
        "stream": False,
    }

    try:
        resp = requests.post(url, json=payload, timeout=180)
        resp.raise_for_status()
        data = resp.json()
        content = data.get("message", {}).get("content", "")
        if not content:
            raise LLMError(f"Empty response from LLM: {data}")
        return content
    except Exception as e:
        raise LLMError(f"Error calling Llama/Ollama: {e}") from e
