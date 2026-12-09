from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import SimpleWorkflowMapper
from linkedapi.types import ProfileUpdateResult, UpdateProfileAboutParams


class UpdateProfileAbout(Operation[UpdateProfileAboutParams, ProfileUpdateResult]):
    """Replace the About section of your own profile. LinkedIn saves the About text together with
    the skills listed in the About section, so those skills are submitted again, unchanged.
    """

    operation_name = "updateProfileAbout"
    mapper = SimpleWorkflowMapper[UpdateProfileAboutParams, ProfileUpdateResult](
        "st.updateProfileAbout", result_model=ProfileUpdateResult
    )
