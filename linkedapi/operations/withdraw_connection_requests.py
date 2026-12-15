from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import WithdrawConnectionRequestsParams


class WithdrawConnectionRequests(Operation[WithdrawConnectionRequestsParams, None]):
    """Withdraw outgoing requests, oldest matching first. Returns no data.

    Limit: 1-50, default 20. Omit older_than for no age filter. Use h, d, w or mo;
    durations above three weeks must be in months. No matching requests is successful.
    Read retrieve_pending_requests to check the state afterwards.
    Withdrawals cannot be restored; re-inviting is blocked for up to three weeks.
    """

    operation_name = "withdrawConnectionRequests"
    mapper = VoidWorkflowMapper[WithdrawConnectionRequestsParams]("st.withdrawConnectionRequests")
