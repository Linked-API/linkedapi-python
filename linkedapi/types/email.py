from __future__ import annotations

from typing import Literal

from linkedapi.types.base import LinkedApiModel
from linkedapi.types.params import BaseActionParams

FindPersonEmailSource = Literal["contactInfo", "provider", "contactInfoThenProvider", "all"]
EmailProviderStatus = Literal[
    "notRequested",
    "noName",
    "noCompanyDomain",
    "companyPageLimitReached",
    "insufficientCredits",
    "found",
    "notFound",
    "unavailable",
]
PersonEmailSource = Literal["contactInfo", "provider"]
PersonEmailType = Literal["work", "personal", "unknown"]
PersonEmailStatus = Literal["valid", "probable"]
ReverseEmailProviderStatus = Literal["found", "notFound", "insufficientCredits", "unavailable"]


class FindPersonEmailParams(BaseActionParams):
    person_url: str
    source: FindPersonEmailSource | None = None
    require_work_email: bool | None = None


class PersonEmail(LinkedApiModel):
    address: str
    source: PersonEmailSource | str
    type: PersonEmailType | str
    status: PersonEmailStatus | str | None = None


class FindPersonEmailResult(LinkedApiModel):
    emails: list[PersonEmail]
    provider_status: EmailProviderStatus | str


class FindPersonByEmailParams(BaseActionParams):
    email: str


class FindPersonByEmailResult(LinkedApiModel):
    person_url: str | None = None
    provider_status: ReverseEmailProviderStatus | str
