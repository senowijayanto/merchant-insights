"""Klien LLM tipis di atas API OpenAI-compatible.

Sengaja tanpa framework: di Fase 3 kamu menambahkan structured output dan
tool calling di sini, baru di Fase 4 berpindah ke LangGraph.
"""

from collections.abc import AsyncIterator
from typing import Protocol

from openai import AsyncOpenAI

from ai_service.config import Settings

SYSTEM_PROMPT = (
    "Kamu adalah asisten untuk merchant makanan dan minuman. "
    "Jawab singkat, dalam bahasa yang dipakai pengguna. "
    "Jika tidak tahu datanya, katakan terus terang."
)


class ChatModel(Protocol):
    def stream(self, question: str) -> AsyncIterator[str]: ...


class OpenAICompatibleChat:
    def __init__(self, settings: Settings) -> None:
        self._client = AsyncOpenAI(
            base_url=settings.llm_base_url,
            api_key=settings.llm_api_key,
            timeout=settings.llm_timeout_seconds,
            max_retries=2,
        )
        self._model = settings.llm_model

    async def stream(self, question: str) -> AsyncIterator[str]:
        response = await self._client.chat.completions.create(
            model=self._model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": question},
            ],
            stream=True,
        )
        async for chunk in response:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
