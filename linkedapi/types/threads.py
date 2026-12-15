from __future__ import annotations

from pydantic import Field

from linkedapi.types.base import LinkedApiModel
from linkedapi.types.params import LimitParams


class ThreadSummary(LinkedApiModel):
    thread_id: str
    name: str
    last_message_at: str
    hashed_url: str | None = None
    urn: str | None = None
    headline: str | None = None
    last_message_preview: str | None = None


class RetrieveThreadsParams(LimitParams):
    limit: int | None = Field(default=None, ge=1, le=500)
    newer_than: str | None = None
