from __future__ import annotations

from typing import Any

import pytest
from conftest import FakeHttpClient
from pydantic import ValidationError

from linkedapi import LinkedApi, NvRetrieveThreadsParams, NvThreadSummary


@pytest.mark.parametrize("has_threads", [True, False])
def test_nv_retrieve_threads_maps_params_and_keeps_inbox_order(
    fake_http_client: FakeHttpClient, has_threads: bool
) -> None:
    client = LinkedApi(fake_http_client)
    operation = client.nv_retrieve_threads
    rows: list[dict[str, Any]] = (
        [
            {
                "threadId": "2-newer",
                "name": "Example Person",
                "lastMessageAt": "2026-12-14T09:30:00.000Z",
                "hashedUrl": "https://www.linkedin.com/in/ACwAAAExampleHashedUrl",
                "urn": "urn:li:member:1",
                "connectionDegree": 1,
                "lastMessagePreview": "Thanks!",
                "messageCount": 12,
                "isArchived": False,
            },
            {
                "threadId": "2-older",
                "name": "Other Person",
                "lastMessageAt": "2026-12-01T12:00:00.000Z",
                "hashedUrl": None,
                "urn": "urn:li:member:2",
                "connectionDegree": None,
                "lastMessagePreview": None,
                "messageCount": 1,
                "isArchived": True,
            },
        ]
        if has_threads
        else []
    )
    params = (
        NvRetrieveThreadsParams(limit=100, newer_than="2w", older_than="1d")
        if has_threads
        else None
    )
    fake_http_client.queue_response(
        result={"workflowId": "wf-threads", "workflowStatus": "pending"}
    )
    fake_http_client.queue_response(
        result={
            "workflowStatus": "completed",
            "completion": {"actionType": "nv.retrieveThreads", "success": True, "data": rows},
        }
    )

    workflow = operation.execute(params)
    result = operation.result(workflow.workflow_id)

    expected_request: dict[str, Any] = {"actionType": "nv.retrieveThreads"}
    if has_threads:
        expected_request.update({"limit": 100, "newerThan": "2w", "olderThan": "1d"})
    assert fake_http_client.calls[0] == ("POST", "/workflows", expected_request)
    assert operation.operation_name == "nvRetrieveThreads"
    assert operation in client.operations
    assert result.errors == []
    assert result.data is not None
    assert all(isinstance(thread, NvThreadSummary) for thread in result.data)
    assert [thread.model_dump(by_alias=True) for thread in result.data] == rows


@pytest.mark.parametrize("limit", [0, 501, 1.5])
def test_nv_retrieve_threads_rejects_invalid_limit(limit: float) -> None:
    with pytest.raises(ValidationError):
        NvRetrieveThreadsParams.model_validate({"limit": limit})
