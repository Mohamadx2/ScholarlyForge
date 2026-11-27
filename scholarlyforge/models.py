\"\"\"Local model client (Ollama).\"\"\"

from __future__ import annotations

from typing import Any

import httpx


class OllamaClient:
    def __init__(self, base_url: str, models: dict[str, str]):
        self.base_url = base_url.rstrip("/")
        self.models = models
        self._client = httpx.Client(timeout=600.0)  # long generations

    def chat(self, role: str, system: str, user: str) -> str:
        model = self.models.get(role) or self.models.get("critic") or "llama3.1:8b"
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "stream": False,
            "options": {
                "temperature": 0.4 if role == "critic" else 0.55,
                "num_ctx": 8192,
            },
        }
        resp = self._client.post(f"{self.base_url}/api/chat", json=payload)
        resp.raise_for_status()
        data = resp.json()
        return data["message"]["content"].strip()
