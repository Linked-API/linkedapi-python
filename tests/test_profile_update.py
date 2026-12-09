from __future__ import annotations

from typing import Any

import pytest
from conftest import FakeHttpClient

from linkedapi import (
    LinkedApi,
    ProfileUpdateResult,
    UpdateProfileAboutParams,
    UpdateProfileIntroParams,
)

ABOUT = "I help B2B teams turn LinkedIn conversations into pipeline."
HEADLINE = "Head of Growth at Example Company"

PROFILE_UPDATE_OPERATIONS = [
    (
        "update_profile_intro",
        "st.updateProfileIntro",
        UpdateProfileIntroParams(headline=HEADLINE, additional_name=""),
        {"headline": HEADLINE, "additionalName": ""},
        {"changed": {"headline": HEADLINE, "additionalName": ""}, "differences": []},
    ),
    (
        "update_profile_about",
        "st.updateProfileAbout",
        UpdateProfileAboutParams(about=ABOUT),
        {"about": ABOUT},
        {
            "changed": {"about": ABOUT},
            "differences": [{"field": "about", "intended": ABOUT + "  ", "submitted": ABOUT}],
        },
    ),
]


def queue_completion(fake_http_client: FakeHttpClient, completion: dict[str, object]) -> None:
    fake_http_client.queue_response(result={"workflowId": "wf1", "workflowStatus": "pending"})
    fake_http_client.queue_response(
        result={"workflowStatus": "completed", "completion": completion}
    )


@pytest.mark.parametrize(
    "operation_name, action_type, params, expected, data", PROFILE_UPDATE_OPERATIONS
)
def test_profile_update_operations_submit_only_passed_fields(
    fake_http_client: FakeHttpClient,
    operation_name: str,
    action_type: str,
    params: Any,
    expected: dict[str, Any],
    data: dict[str, Any],
) -> None:
    sdk = LinkedApi(fake_http_client)
    operation = getattr(sdk, operation_name)
    queue_completion(fake_http_client, {"actionType": action_type, "success": True, "data": data})

    started = operation.execute(params)
    result = operation.result(started.workflow_id)

    assert operation in sdk.operations
    assert fake_http_client.calls[0][2] == {"actionType": action_type, **expected}
    assert isinstance(result.data, ProfileUpdateResult)
    assert result.data.model_dump(by_alias=True, exclude_none=True) == data
    assert result.errors == []


@pytest.mark.parametrize(
    "operation_name, action_type, params, expected, data", PROFILE_UPDATE_OPERATIONS
)
def test_profile_update_operations_return_unconfirmed_errors(
    fake_http_client: FakeHttpClient,
    operation_name: str,
    action_type: str,
    params: Any,
    expected: dict[str, Any],
    data: dict[str, Any],
) -> None:
    sdk = LinkedApi(fake_http_client)
    operation = getattr(sdk, operation_name)
    error = {"type": "profileUpdateUnconfirmed", "message": "Fixture error"}
    queue_completion(
        fake_http_client, {"actionType": action_type, "success": False, "error": error}
    )

    started = operation.execute(params)
    result = operation.result(started.workflow_id)

    assert result.data is None
    assert [item.type for item in result.errors] == ["profileUpdateUnconfirmed"]
