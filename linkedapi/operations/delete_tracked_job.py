from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import DeleteTrackedJobParams


class DeleteTrackedJob(Operation[DeleteTrackedJobParams, None]):
    """Remove a job from the job tracker. LinkedIn treats this as permanent: the job leaves the
    tracker from whichever stage it was in, and its applied stamp is lost.
    """

    operation_name = "deleteTrackedJob"
    mapper = VoidWorkflowMapper[DeleteTrackedJobParams]("st.deleteTrackedJob")
