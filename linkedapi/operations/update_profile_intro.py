from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import SimpleWorkflowMapper
from linkedapi.types import ProfileUpdateResult, UpdateProfileIntroParams


class UpdateProfileIntro(Operation[UpdateProfileIntroParams, ProfileUpdateResult]):
    """Change the first name, last name, additional name or headline on your own profile. Every
    field is optional: what you pass changes, and what you leave out keeps its current value.
    LinkedIn saves the intro as one form, so the intro fields you do not change are submitted
    again with the values they hold.
    """

    operation_name = "updateProfileIntro"
    mapper = SimpleWorkflowMapper[UpdateProfileIntroParams, ProfileUpdateResult](
        "st.updateProfileIntro", result_model=ProfileUpdateResult
    )
