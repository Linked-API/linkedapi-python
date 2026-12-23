from __future__ import annotations

import pytest
from pydantic import ValidationError

from linkedapi import LinkedApi, LinkedApiConfig, RetrieveThreadsParams, ThreadSummary


def test_retrieve_threads_maps_params_and_keeps_inbox_order() -> None:
    client = LinkedApi(LinkedApiConfig(linked_api_token="x", identification_token="y"))
    operation = client.retrieve_threads
    assert operation.operation_name == "retrieveThreads"
    assert operation in client.operations
    assert operation.mapper.map_request(
        RetrieveThreadsParams(limit=100, newer_than="2w", older_than="1d", folder="archived")
    ) == {
        "actionType": "st.retrieveThreads",
        "limit": 100,
        "newerThan": "2w",
        "olderThan": "1d",
        "folder": "archived",
    }
    assert operation.mapper.map_request(RetrieveThreadsParams()) == {
        "actionType": "st.retrieveThreads"
    }

    rows = [
        {
            "threadId": "2-newer",
            "name": "Example Person",
            "lastMessageAt": "2026-12-14T09:30:00.000Z",
            "hashedUrl": "https://www.linkedin.com/in/ACoAAExample",
            "urn": "urn:li:member:1",
            "headline": "Product Manager",
            "lastMessagePreview": "Thanks!",
            "threadUrl": "https://www.linkedin.com/messaging/thread/2-newer/",
            "isInMail": False,
            "isStarred": True,
            "isMuted": False,
            "isPendingMessageRequest": False,
        },
        {
            "threadId": "2-older",
            "name": "Other Person",
            "lastMessageAt": "2026-12-01T12:00:00.000Z",
            "hashedUrl": None,
            "urn": None,
            "headline": None,
            "lastMessagePreview": None,
            "threadUrl": None,
            "isInMail": None,
            "isStarred": None,
            "isMuted": None,
            "isPendingMessageRequest": None,
        },
    ]
    for data in (rows, []):
        result = operation.mapper.map_response(
            {"actionType": "st.retrieveThreads", "success": True, "data": data}
        )
        assert result.errors == []
        assert result.data is not None
        assert all(isinstance(thread, ThreadSummary) for thread in result.data)
        assert [thread.model_dump(by_alias=True) for thread in result.data] == data


@pytest.mark.parametrize("limit", [0, 501, 1.5])
def test_retrieve_threads_rejects_invalid_limit(limit: float) -> None:
    with pytest.raises(ValidationError):
        RetrieveThreadsParams.model_validate({"limit": limit})
