from __future__ import annotations

import pytest
from pydantic import ValidationError

from linkedapi import LinkedApi, LinkedApiConfig, WithdrawConnectionRequestsParams


def test_withdraw_requests_maps_params_and_returns_no_data() -> None:
    client = LinkedApi(LinkedApiConfig(linked_api_token="x", identification_token="y"))
    operation = client.withdraw_connection_requests
    assert operation.operation_name == "withdrawConnectionRequests"
    assert operation in client.operations
    assert operation.mapper.map_request(
        WithdrawConnectionRequestsParams(older_than="3mo", limit=2)
    ) == {
        "actionType": "st.withdrawConnectionRequests",
        "olderThan": "3mo",
        "limit": 2,
    }
    assert operation.mapper.map_request(WithdrawConnectionRequestsParams()) == {
        "actionType": "st.withdrawConnectionRequests"
    }

    result = operation.mapper.map_response(
        {"actionType": "st.withdrawConnectionRequests", "success": True}
    )
    assert result.errors == []
    assert result.data is None


@pytest.mark.parametrize("limit", [0, 51, 1.5])
def test_withdraw_requests_rejects_invalid_limit(limit: float) -> None:
    with pytest.raises(ValidationError):
        WithdrawConnectionRequestsParams.model_validate({"limit": limit})
