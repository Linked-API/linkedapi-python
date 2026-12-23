from __future__ import annotations

from typing import Literal

from pydantic import Field

from linkedapi.types.base import LinkedApiModel
from linkedapi.types.params import LimitParams

ThreadFolder = Literal["focused", "other", "archived", "spam"]


class ThreadSummary(LinkedApiModel):
    thread_id: str
    name: str
    last_message_at: str
    hashed_url: str | None = None
    urn: str | None = None
    headline: str | None = None
    last_message_preview: str | None = None
    thread_url: str | None = None
    is_in_mail: bool | None = None
    is_starred: bool | None = None
    is_muted: bool | None = None
    is_pending_message_request: bool | None = None


class RetrieveThreadsParams(LimitParams):
    limit: int | None = Field(default=None, ge=1, le=500)
    newer_than: str | None = None
    older_than: str | None = None
    folder: ThreadFolder | None = None


class NvThreadSummary(LinkedApiModel):
    thread_id: str
    name: str
    last_message_at: str
    hashed_url: str | None = None
    urn: str
    connection_degree: Literal[1, 2, 3] | int | None = None
    last_message_preview: str | None = None
    message_count: int
    is_archived: bool


class NvRetrieveThreadsParams(LimitParams):
    limit: int | None = Field(default=None, ge=1, le=500)
    newer_than: str | None = None
    older_than: str | None = None
