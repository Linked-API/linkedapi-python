from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import UnfollowPersonParams


class UnfollowPerson(Operation[UnfollowPersonParams, None]):
    """Unfollow a person. A connection, if there is one, stays. Unfollowing a person the account
    does not follow succeeds and changes nothing.
    """

    operation_name = "unfollowPerson"
    mapper = VoidWorkflowMapper[UnfollowPersonParams]("st.unfollowPerson")
