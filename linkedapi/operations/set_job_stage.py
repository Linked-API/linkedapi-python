from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import SetJobStageParams


class SetJobStage(Operation[SetJobStageParams, None]):
    """Move a tracked job to another stage. It records a stage and submits no application, whatever
    the stage is called. Pass "current_stage" when you know it: that stage is searched first, and
    the rest are still searched after it, so a wrong value only costs time.
    """

    operation_name = "setJobStage"
    mapper = VoidWorkflowMapper[SetJobStageParams]("st.setJobStage")
