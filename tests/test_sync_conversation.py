from __future__ import annotations

import pytest
from conftest import FakeHttpClient
from pydantic import ValidationError

from linkedapi import LinkedApi, SyncConversationParams, SyncConversationResult


@pytest.mark.parametrize(
    "target",
    [{"personUrl": "https://www.linkedin.com/in/fixture-person"}, {"threadId": "2-fixture"}],
)
def test_sync_conversation_maps_one_target_and_sync_deadline(
    fake_http_client: FakeHttpClient, target: dict[str, str]
) -> None:
    operation = LinkedApi(fake_http_client).sync_conversation
    fake_http_client.queue_response(result={"workflowId": "wf-sync", "workflowStatus": "pending"})
    fake_http_client.queue_response(
        result={
            "workflowStatus": "completed",
            "completion": {
                "actionType": "st.syncConversation",
                "success": True,
                "data": {"syncUntil": "2027-01-04T12:00:00.000Z"},
            },
        }
    )
    params = SyncConversationParams.model_validate({**target, "days": 14})

    workflow = operation.execute(params)
    result = operation.result(workflow.workflow_id)

    assert fake_http_client.calls[0] == (
        "POST",
        "/workflows",
        {"actionType": "st.syncConversation", **target, "days": 14},
    )
    assert result.errors == []
    assert isinstance(result.data, SyncConversationResult)
    assert result.data.sync_until == "2027-01-04T12:00:00.000Z"


@pytest.mark.parametrize(
    "target",
    [
        {},
        {"person_url": "https://www.linkedin.com/in/fixture-person", "thread_id": "2-fixture"},
        {"thread_id": "x" * 59},
    ],
)
def test_sync_conversation_rejects_missing_ambiguous_or_overlong_target(
    target: dict[str, str],
) -> None:
    with pytest.raises(ValidationError):
        SyncConversationParams.model_validate(target)


def test_sync_conversation_accepts_maximum_thread_id_length() -> None:
    params = SyncConversationParams(thread_id="x" * 58)

    assert params.model_dump(by_alias=True, exclude_none=True) == {"threadId": "x" * 58}
