from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import ArrayWorkflowMapper
from linkedapi.types import RetrieveTrackedJobsParams, TrackedJob


class RetrieveTrackedJobs(Operation[RetrieveTrackedJobsParams, list[TrackedJob]]):
    """Read one stage of the account's LinkedIn job tracker. A stage records where a job sits in
    the tracker, not what reached the employer: "applied" holds jobs LinkedIn saw an application
    start for AND jobs set_job_stage moved there, which submits nothing.
    """

    operation_name = "retrieveTrackedJobs"
    mapper = ArrayWorkflowMapper[RetrieveTrackedJobsParams, TrackedJob](
        "st.retrieveTrackedJobs", TrackedJob
    )
