from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import UnarchiveJobParams


class UnarchiveJob(Operation[UnarchiveJobParams, None]):
    """Take a job out of the archived stage into the stage you name. A job already in that stage
    succeeds; any other job that is not archived fails with jobNotArchived.
    """

    operation_name = "unarchiveJob"
    mapper = VoidWorkflowMapper[UnarchiveJobParams]("st.unarchiveJob")
