from __future__ import annotations

from linkedapi.types.base import LinkedApiModel
from linkedapi.types.params import BaseActionParams


class UpdateProfileIntroParams(BaseActionParams):
    first_name: str | None = None
    last_name: str | None = None
    additional_name: str | None = None
    headline: str | None = None


class UpdateProfileAboutParams(BaseActionParams):
    about: str


class ProfileUpdateChanges(LinkedApiModel):
    first_name: str | None = None
    last_name: str | None = None
    additional_name: str | None = None
    headline: str | None = None
    about: str | None = None


class ProfileUpdateDifference(LinkedApiModel):
    field: str
    intended: str
    submitted: str | None


class ProfileUpdateResult(LinkedApiModel):
    changed: ProfileUpdateChanges
    differences: list[ProfileUpdateDifference]
