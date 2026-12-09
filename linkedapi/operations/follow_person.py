from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import FollowPersonParams


class FollowPerson(Operation[FollowPersonParams, None]):
    """Follow a person. Following sends no connection request. Following a person the account
    already follows succeeds and changes nothing.
    """

    operation_name = "followPerson"
    mapper = VoidWorkflowMapper[FollowPersonParams]("st.followPerson")
