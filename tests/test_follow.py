from __future__ import annotations

from typing import Any

import pytest
from conftest import FakeHttpClient

from linkedapi import (
    FollowCompanyParams,
    FollowPersonParams,
    LinkedApi,
    UnfollowCompanyParams,
    UnfollowPersonParams,
)

PERSON_URL = "https://www.linkedin.com/in/person1"
COMPANY_URL = "https://www.linkedin.com/company/company1"

FOLLOW_OPERATIONS = [
    (
        "follow_person",
        "st.followPerson",
        FollowPersonParams(person_url=PERSON_URL),
        {"personUrl": PERSON_URL},
        "personNotFound",
    ),
    (
        "unfollow_person",
        "st.unfollowPerson",
        UnfollowPersonParams(person_url=PERSON_URL),
        {"personUrl": PERSON_URL},
        "personNotFound",
    ),
    (
        "follow_company",
        "st.followCompany",
        FollowCompanyParams(company_url=COMPANY_URL),
        {"companyUrl": COMPANY_URL},
        "companyNotFound",
    ),
    (
        "unfollow_company",
        "st.unfollowCompany",
        UnfollowCompanyParams(company_url=COMPANY_URL),
        {"companyUrl": COMPANY_URL},
        "companyNotFound",
    ),
]


def queue_completion(fake_http_client: FakeHttpClient, completion: dict[str, object]) -> None:
    fake_http_client.queue_response(result={"workflowId": "wf1", "workflowStatus": "pending"})
    fake_http_client.queue_response(
        result={"workflowStatus": "completed", "completion": completion}
    )


@pytest.mark.parametrize(
    "operation_name, action_type, params, expected, not_found", FOLLOW_OPERATIONS
)
def test_follow_operations_submit_their_root_action(
    fake_http_client: FakeHttpClient,
    operation_name: str,
    action_type: str,
    params: Any,
    expected: dict[str, Any],
    not_found: str,
) -> None:
    sdk = LinkedApi(fake_http_client)
    operation = getattr(sdk, operation_name)
    queue_completion(fake_http_client, {"actionType": action_type, "success": True})

    started = operation.execute(params)
    result = operation.result(started.workflow_id)

    assert operation in sdk.operations
    assert fake_http_client.calls[0][2] == {"actionType": action_type, **expected}
    assert result.data is None
    assert result.errors == []


@pytest.mark.parametrize(
    "operation_name, action_type, params, expected, not_found", FOLLOW_OPERATIONS
)
def test_follow_operations_return_not_found_errors(
    fake_http_client: FakeHttpClient,
    operation_name: str,
    action_type: str,
    params: Any,
    expected: dict[str, Any],
    not_found: str,
) -> None:
    sdk = LinkedApi(fake_http_client)
    operation = getattr(sdk, operation_name)
    error = {"type": not_found, "message": "Fixture error"}
    queue_completion(
        fake_http_client, {"actionType": action_type, "success": False, "error": error}
    )

    started = operation.execute(params)
    result = operation.result(started.workflow_id)

    assert result.data is None
    assert [item.type for item in result.errors] == [not_found]


@pytest.mark.parametrize("error_type", ["personNotFollowable", "selfProfileNotAllowed"])
def test_follow_person_returns_person_errors(
    fake_http_client: FakeHttpClient, error_type: str
) -> None:
    sdk = LinkedApi(fake_http_client)
    error = {"type": error_type, "message": "Fixture error"}
    queue_completion(
        fake_http_client, {"actionType": "st.followPerson", "success": False, "error": error}
    )

    started = sdk.follow_person.execute(FollowPersonParams(person_url=PERSON_URL))
    result = sdk.follow_person.result(started.workflow_id)

    assert result.data is None
    assert [item.type for item in result.errors] == [error_type]
