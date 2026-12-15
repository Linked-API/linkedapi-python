from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import UnsavePostParams


class UnsavePost(Operation[UnsavePostParams, None]):
    operation_name = "unsavePost"
    mapper = VoidWorkflowMapper[UnsavePostParams]("st.unsavePost")
