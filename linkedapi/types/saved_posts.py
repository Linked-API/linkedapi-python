from __future__ import annotations

from pydantic import Field

from linkedapi.types.base import LinkedApiModel
from linkedapi.types.params import LimitParams
from linkedapi.types.post import PostAuthor, PostTargetParams


class SavedPost(LinkedApiModel):
    url: str | None = None
    time: str | None = None
    activity_urn: str | None = None
    author: PostAuthor | None = None
    text: str | None = None


class RetrieveSavedPostsParams(LimitParams):
    limit: int | None = Field(default=None, ge=1, le=100)


class SavePostParams(PostTargetParams):
    pass


class UnsavePostParams(PostTargetParams):
    pass
