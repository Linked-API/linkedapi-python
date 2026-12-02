from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import UnsaveJobParams


class UnsaveJob(Operation[UnsaveJobParams, None]):
    """Unsave a job, taking it out of the job tracker. Unsaving a job that is not saved succeeds
    and changes nothing; a job that had reached "applied" loses its applied stamp.
    """

    operation_name = "unsaveJob"
    mapper = VoidWorkflowMapper[UnsaveJobParams]("st.unsaveJob")
