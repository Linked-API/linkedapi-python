from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import SaveJobParams


class SaveJob(Operation[SaveJobParams, None]):
    """Save a job, which is what puts it in the job tracker. Saving a job that is already saved
    succeeds and changes nothing else, except that a job re-saved after it reached "applied" loses
    its applied stamp.
    """

    operation_name = "saveJob"
    mapper = VoidWorkflowMapper[SaveJobParams]("st.saveJob")
