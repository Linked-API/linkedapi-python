from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import FollowCompanyParams


class FollowCompany(Operation[FollowCompanyParams, None]):
    """Follow a company page. Following a company the account already follows succeeds and changes
    nothing.
    """

    operation_name = "followCompany"
    mapper = VoidWorkflowMapper[FollowCompanyParams]("st.followCompany")
