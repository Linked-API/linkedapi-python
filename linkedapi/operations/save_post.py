from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import VoidWorkflowMapper
from linkedapi.types import SavePostParams


class SavePost(Operation[SavePostParams, None]):
    operation_name = "savePost"
    mapper = VoidWorkflowMapper[SavePostParams]("st.savePost")
