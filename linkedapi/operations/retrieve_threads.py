from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import ArrayWorkflowMapper
from linkedapi.types import RetrieveThreadsParams, ThreadSummary


class RetrieveThreads(Operation[RetrieveThreadsParams, list[ThreadSummary]]):
    """Retrieve the conversations of the standard LinkedIn inbox, newest activity first."""

    operation_name = "retrieveThreads"
    mapper = ArrayWorkflowMapper[RetrieveThreadsParams, ThreadSummary](
        "st.retrieveThreads",
        ThreadSummary,
    )
