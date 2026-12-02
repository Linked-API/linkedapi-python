from __future__ import annotations

from typing import Literal

from linkedapi.types.base import LinkedApiModel
from linkedapi.types.params import BaseActionParams

# The stages of the LinkedIn job tracker, as retrieve_tracked_jobs reads them.
JobStage = Literal["saved", "draft", "clickedApply", "applied", "interview", "archived"]
# The stages a job can be moved to. "draft" and "clickedApply" are not here: LinkedIn puts a job
# in them itself and offers no control that moves one there, and "inProgress" is the stage its own
# dialog offers for both.
JobStageTarget = Literal["saved", "inProgress", "applied", "interview"]


class TrackedJob(LinkedApiModel):
    """One job of a tracker stage. "marked_applied_date" is how long ago the job first reached
    "applied" or a stage beyond it - not when anyone marked it applied, and never proof that an
    application was sent. It survives every later stage, including archiving and a return to
    "saved", and is lost when the job leaves the tracker."""

    job_id: str | None = None
    urn: str | None = None
    job_url: str | None = None
    title: str | None = None
    company_name: str | None = None
    location: str | None = None
    workplace_type: str | None = None
    posted_date: str | None = None
    marked_applied_date: str | None = None


class RetrieveTrackedJobsParams(BaseActionParams):
    stage: JobStage
    # 1 to 100; 10 by default.
    limit: int | None = None


class SaveJobParams(BaseActionParams):
    job_url: str


class UnsaveJobParams(BaseActionParams):
    job_url: str


class SetJobStageParams(BaseActionParams):
    job_url: str
    stage: JobStageTarget
    # The stage the job is in now. It is searched first and the other stages are still
    # searched after it, so a wrong value costs time rather than failing the call.
    current_stage: JobStage | None = None


class ArchiveJobParams(BaseActionParams):
    job_url: str
    # The stage the job is in now. It is searched first and the other stages are still
    # searched after it, so a wrong value costs time rather than failing the call.
    current_stage: JobStage | None = None


class UnarchiveJobParams(BaseActionParams):
    job_url: str
    # The stage to take the job out of "archived" into.
    stage: JobStageTarget


class DeleteTrackedJobParams(BaseActionParams):
    job_url: str
    # The stage the job is in now. It is searched first and the other stages are still
    # searched after it, so a wrong value costs time rather than failing the call.
    current_stage: JobStage | None = None
