from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import ArrayWorkflowMapper
from linkedapi.types import RetrieveSavedPostsParams, SavedPost


class RetrieveSavedPosts(Operation[RetrieveSavedPostsParams, list[SavedPost]]):
    """Retrieve posts from the saved list, newest saved first."""

    operation_name = "retrieveSavedPosts"
    mapper = ArrayWorkflowMapper[RetrieveSavedPostsParams, SavedPost](
        "st.retrieveSavedPosts",
        SavedPost,
    )
