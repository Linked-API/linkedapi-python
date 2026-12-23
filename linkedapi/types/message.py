from __future__ import annotations

from typing import Literal

from pydantic import Field, model_validator

from linkedapi.types.base import LinkedApiModel
from linkedapi.types.params import BaseActionParams

ConversationType = Literal["st", "nv"]
InboxType = Literal["st", "nv", "rc"]
MessageSender = Literal["us", "them"]


class SendMessageManageConversation(LinkedApiModel):
    operation: str


class SendMessageParams(BaseActionParams):
    text: str
    person_url: str | None = None
    thread_id: str | None = None
    manage_conversation: SendMessageManageConversation | None = None


class SyncConversationParams(BaseActionParams):
    person_url: str | None = None
    thread_id: str | None = Field(default=None, max_length=58)
    days: int | None = None

    @model_validator(mode="after")
    def validate_target(self) -> SyncConversationParams:
        if (self.person_url is None) == (self.thread_id is None):
            msg = "Provide exactly one of person_url and thread_id"
            raise ValueError(msg)
        return self


class SyncConversationResult(LinkedApiModel):
    sync_until: str


class SyncInboxParams(BaseActionParams):
    pass


class ManageConversationParams(BaseActionParams):
    thread_id: str
    operation: str


class NvSendMessageParams(BaseActionParams):
    text: str
    person_url: str | None = None
    subject: str | None = None
    thread_id: str | None = None


class RcSendMessageParams(BaseActionParams):
    text: str
    person_url: str | None = None
    subject: str | None = None
    thread_id: str | None = None
    allow_paid_credit: bool | None = None


class RcSendMessageResult(LinkedApiModel):
    credit_used: bool


class RcSyncInboxParams(BaseActionParams):
    pass


class NvSyncConversationParams(BaseActionParams):
    person_url: str
    days: int | None = None


class NvSyncConversationResult(LinkedApiModel):
    sync_until: str


class NvSyncInboxParams(BaseActionParams):
    pass


class NvManageConversationParams(BaseActionParams):
    thread_id: str
    operation: str


class ConversationPollRequest(LinkedApiModel):
    person_url: str
    type: ConversationType
    since: str | None = None


class Message(LinkedApiModel):
    id: str | None = None
    sender: MessageSender | str | None = None
    text: str | None = None
    time: str | None = None
    thread_id: str | None = None


class ConversationPollResult(LinkedApiModel):
    person_urn: str | None = None
    person_url: str | None = None
    type: ConversationType | str | None = None
    messages: list[Message] | None = None
    since: str | None = None
    sync_until: str | None = None


class InboxPollRequest(LinkedApiModel):
    since: str | None = None
    type: InboxType | None = None
    thread_id: str | None = None
    person_url: str | None = None


class InboxPersonPollRequest(InboxPollRequest):
    person_url: str


class InboxMessage(LinkedApiModel):
    id: str | None = None
    type: InboxType | str | None = None
    thread_id: str | None = None
    person_urn: str | None = None
    person_hashed_url: str | None = None
    person_public_url: str | None = None
    person_recruiter_url: str | None = None
    # Deprecated: use person_hashed_url. Still returned by the API for compatibility.
    person_url: str | None = None
    sender: MessageSender | str | None = None
    text: str | None = None
    time: str | None = None


class InboxPersonMessage(InboxMessage):
    inbox_message_id: str | None = None


class InboxPersonThread(LinkedApiModel):
    thread_id: str | None = None
    type: InboxType | str | None = None
    person_urn: str | None = None
    history_from: str | None = None
    history_complete: bool = False


class InboxPersonPollResult(LinkedApiModel):
    messages: list[InboxPersonMessage] = Field(default_factory=list)
    threads: list[InboxPersonThread] = Field(default_factory=list)
