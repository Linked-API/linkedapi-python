from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import ArrayWorkflowMapper
from linkedapi.types import NvRetrieveThreadsParams, NvThreadSummary


class NvRetrieveThreads(Operation[NvRetrieveThreadsParams, list[NvThreadSummary]]):
    """List Sales Navigator inbox conversations without marking them read, newest activity first."""

    operation_name = "nvRetrieveThreads"
    mapper = ArrayWorkflowMapper[NvRetrieveThreadsParams, NvThreadSummary](
        "nv.retrieveThreads",
        NvThreadSummary,
    )
