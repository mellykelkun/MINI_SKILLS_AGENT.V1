from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests


class OllamaError(RuntimeError):
    """Raised when a local Ollama operation fails."""


@dataclass(frozen=True)
class ChatMessage:
    role: str
    content: str


class OllamaClient:
    def __init__(
        self,
        base_url: str,
        timeout_seconds: int = 180,
        max_retries: int = 2,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries

    def list_models(self) -> list[str]:
        url = f"{self.base_url}/api/tags"
        payload = self._request_json("GET", url)
        models = payload.get("models", [])
        return [m.get("name", "") for m in models if m.get("name")]

    def chat(
        self,
        model: str,
        messages: list[ChatMessage],
        temperature: float,
        num_predict: int,
    ) -> str:
        url = f"{self.base_url}/api/chat"
        body: dict[str, Any] = {
            "model": model,
            "messages": [m.__dict__ for m in messages],
            "stream": False,
            "options": {
                "temperature": temperature,
                "num_predict": num_predict,
            },
        }
        payload = self._request_json("POST", url, json=body)
        message = payload.get("message", {})
        content = message.get("content", "").strip()
        if not content:
            raise OllamaError("La reponse Ollama est vide.")
        return content

    def _request_json(self, method: str, url: str, **kwargs: Any) -> dict[str, Any]:
        last_error: Exception | None = None
        for attempt in range(self.max_retries + 1):
            try:
                response = requests.request(method, url, timeout=self.timeout_seconds, **kwargs)
                if response.status_code >= 400:
                    detail = response.text.strip()
                    raise OllamaError(
                        f"Erreur Ollama HTTP {response.status_code}: {detail or 'aucun detail'}"
                    )
                return response.json()
            except (requests.RequestException, ValueError, OllamaError) as exc:
                last_error = exc
                if attempt >= self.max_retries:
                    break

        raise OllamaError(
            "Impossible de contacter Ollama. "
            "Verifie que le serveur est lance (ollama serve) et accessible localement. "
            f"Detail: {last_error}"
        )
