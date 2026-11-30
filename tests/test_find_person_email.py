from __future__ import annotations

import pytest
from conftest import FakeHttpClient

from linkedapi import (
    FindPersonByEmailParams,
    FindPersonEmailParams,
    LinkedApi,
    LinkedApiError,
)

PERSON_URL = "https://www.linkedin.com/in/example-person"
EMAIL = "person@example.com"


def queue_completion(fake_http_client: FakeHttpClient, completion: dict[str, object]) -> None:
    fake_http_client.queue_response(result={"workflowId": "wf1", "workflowStatus": "pending"})
    fake_http_client.queue_response(
        result={"workflowStatus": "completed", "completion": completion}
    )


def test_find_person_email_request_and_result(fake_http_client: FakeHttpClient) -> None:
    sdk = LinkedApi(fake_http_client)
    data = {
        "emails": [
            {"address": "jane@gmail.com", "source": "contactInfo", "type": "personal"},
            {
                "address": "jane.doe@acme.com",
                "source": "provider",
                "type": "work",
                "status": "valid",
            },
        ],
        "providerStatus": "found",
    }
    queue_completion(
        fake_http_client, {"actionType": "st.findPersonEmail", "success": True, "data": data}
    )

    started = sdk.find_person_email.execute(
        FindPersonEmailParams(
            person_url=PERSON_URL, source="contactInfoThenProvider", require_work_email=True
        )
    )
    result = sdk.find_person_email.result(started.workflow_id)

    assert sdk.find_person_email in sdk.operations
    assert fake_http_client.calls[0] == (
        "POST",
        "/workflows",
        {
            "actionType": "st.findPersonEmail",
            "personUrl": PERSON_URL,
            "source": "contactInfoThenProvider",
            "requireWorkEmail": True,
        },
    )
    assert result.errors == []
    assert result.data is not None
    assert result.data.provider_status == "found"
    assert result.data.model_dump(by_alias=True, exclude_none=True) == data


def test_find_person_email_omits_unset_source(fake_http_client: FakeHttpClient) -> None:
    sdk = LinkedApi(fake_http_client)
    queue_completion(
        fake_http_client,
        {
            "actionType": "st.findPersonEmail",
            "success": True,
            "data": {"emails": [], "providerStatus": "notRequested"},
        },
    )

    sdk.find_person_email.execute(FindPersonEmailParams(person_url=PERSON_URL))

    assert fake_http_client.calls[0][2] == {
        "actionType": "st.findPersonEmail",
        "personUrl": PERSON_URL,
    }


def test_find_person_email_rejects_an_unknown_source() -> None:
    with pytest.raises(ValueError):
        FindPersonEmailParams.model_validate({"personUrl": PERSON_URL, "source": "guess"})


def test_find_person_email_returns_the_action_error(fake_http_client: FakeHttpClient) -> None:
    sdk = LinkedApi(fake_http_client)
    error = {"type": "personNotFound", "message": "The provided URL is not an existing person."}
    queue_completion(
        fake_http_client, {"actionType": "st.findPersonEmail", "success": False, "error": error}
    )

    started = sdk.find_person_email.execute(FindPersonEmailParams(person_url=PERSON_URL))
    result = sdk.find_person_email.result(started.workflow_id)

    assert result.data is None
    assert [item.model_dump() for item in result.errors] == [error]


def test_find_person_email_raises_insufficient_enrichment_credits(
    fake_http_client: FakeHttpClient,
) -> None:
    sdk = LinkedApi(fake_http_client)
    fake_http_client.queue_error(
        LinkedApiError("insufficientEnrichmentCredits", "Insufficient enrichment credits")
    )

    with pytest.raises(LinkedApiError) as error:
        sdk.find_person_email.execute(
            FindPersonEmailParams(person_url=PERSON_URL, source="provider")
        )

    assert error.value.type == "insufficientEnrichmentCredits"


@pytest.mark.parametrize(
    "data",
    [
        {"personUrl": "https://www.linkedin.com/in/jane-doe", "providerStatus": "found"},
        {"personUrl": None, "providerStatus": "notFound"},
    ],
)
def test_find_person_by_email_request_and_result(
    fake_http_client: FakeHttpClient, data: dict[str, object]
) -> None:
    sdk = LinkedApi(fake_http_client)
    queue_completion(
        fake_http_client, {"actionType": "st.findPersonByEmail", "success": True, "data": data}
    )

    started = sdk.find_person_by_email.execute(FindPersonByEmailParams(email=EMAIL))
    result = sdk.find_person_by_email.result(started.workflow_id)

    assert sdk.find_person_by_email in sdk.operations
    assert fake_http_client.calls[0] == (
        "POST",
        "/workflows",
        {"actionType": "st.findPersonByEmail", "email": EMAIL},
    )
    assert result.errors == []
    assert result.data is not None
    assert result.data.person_url == data["personUrl"]
    assert result.data.provider_status == data["providerStatus"]
