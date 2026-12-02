from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import ArchiveJobParams


class ArchiveJob(Operation[ArchiveJobParams, None]):
    """Move a tracked job to the archived stage. Archiving a job that is already archived succeeds
    and changes nothing, and an archived job keeps its applied stamp.
    """

    operation_name = "archiveJob"
    mapper = VoidWorkflowMapper[ArchiveJobParams]("st.archiveJob")
