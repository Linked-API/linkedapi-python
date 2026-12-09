from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import UnfollowCompanyParams


class UnfollowCompany(Operation[UnfollowCompanyParams, None]):
    """Unfollow a company page. Unfollowing a company the account does not follow succeeds and
    changes nothing.
    """

    operation_name = "unfollowCompany"
    mapper = VoidWorkflowMapper[UnfollowCompanyParams]("st.unfollowCompany")
