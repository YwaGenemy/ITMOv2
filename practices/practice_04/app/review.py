"""Обработка POST /api/reviews без привязки к HTTP-серверу."""

import json
import uuid

from app.llm import LLMClient


def handle_review(body: bytes, llm: LLMClient, *, deadline_s: float = 10.0) -> tuple[int, dict]:
    request_id = uuid.uuid4().hex
    payload = json.loads(body)
    result = llm.review(payload["diff"])
    return 200, {**result, "request_id": request_id}
