from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from ai_service.config import get_settings
from ai_service.llm import ChatModel, OpenAICompatibleChat

app = FastAPI(title="ai-service", version="0.1.0")


class ChatRequest(BaseModel):
    merchant_id: int = Field(gt=0)
    question: str = Field(min_length=1, max_length=2000)


def get_chat_model() -> ChatModel:
    return OpenAICompatibleChat(get_settings())


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/chat")
async def chat(
    req: ChatRequest,
    model: Annotated[ChatModel, Depends(get_chat_model)],
) -> StreamingResponse:
    """Streaming jawaban dengan Server-Sent Events.

    TODO(minggu 4): ambil data penjualan merchant_id dari merchant-api lewat gRPC (tool calling).
    """

    async def events() -> AsyncIterator[str]:
        async for token in model.stream(req.question):
            yield f"data: {token}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(events(), media_type="text/event-stream")
