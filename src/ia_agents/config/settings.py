from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv

from ia_agents.config.models import ModelRouting


@dataclass(frozen=True)
class OllamaSettings:
    base_url: str
    timeout_seconds: int
    max_retries: int


@dataclass(frozen=True)
class GenerationSettings:
    temperature: float
    num_predict: int


@dataclass(frozen=True)
class AppSettings:
    ollama: OllamaSettings
    models: ModelRouting
    generation: GenerationSettings


@lru_cache(maxsize=1)
def get_settings() -> AppSettings:
    load_dotenv()

    ollama = OllamaSettings(
        base_url=os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434").rstrip("/"),
        timeout_seconds=int(os.getenv("OLLAMA_TIMEOUT_SECONDS", "180")),
        max_retries=int(os.getenv("OLLAMA_MAX_RETRIES", "2")),
    )

    model_routing = ModelRouting(
        architect=os.getenv("MODEL_ARCHITECT", "qwen2.5-coder:7b"),
        backend=os.getenv("MODEL_BACKEND", "qwen2.5-coder:7b"),
        frontend=os.getenv("MODEL_FRONTEND", "qwen2.5-coder:7b"),
        reviewer=os.getenv("MODEL_REVIEWER", "llama3.1:8b"),
        tests=os.getenv("MODEL_TESTS", "qwen2.5-coder:7b"),
        fallback=os.getenv("MODEL_FALLBACK", "qwen2.5-coder:3b"),
    )

    generation = GenerationSettings(
        temperature=float(os.getenv("DEFAULT_TEMPERATURE", "0.2")),
        num_predict=int(os.getenv("DEFAULT_NUM_PREDICT", "1600")),
    )

    return AppSettings(ollama=ollama, models=model_routing, generation=generation)
