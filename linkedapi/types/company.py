from __future__ import annotations

from typing import Literal, TypeAlias

from pydantic import Field

from linkedapi.types.base import LinkedApiModel
from linkedapi.types.jobs import JobDatePosted, SearchJobResult
from linkedapi.types.params import BaseActionParams, LimitParams, LimitSinceParams
from linkedapi.types.person import YearsOfExperience
from linkedapi.types.post import Post
from linkedapi.types.viewer_state import (
    ConnectionDegree,
    NvConnectionDegreeFilter,
    PersonViewerState,
)


class StCompanyEmployee(LinkedApiModel):
    name: str | None = None
    urn: str | None = None
    public_url: str | None = None
    headline: str | None = None
    location: str | None = None
    avatar_url: str | None = None
    viewer_state: PersonViewerState | None = None


class StCompanyDm(LinkedApiModel):
    name: str | None = None
    urn: str | None = None
    public_url: str | None = None
    headline: str | None = None
    location: str | None = None
    avatar_url: str | None = None
    country_code: str | None = None
    viewer_state: PersonViewerState | None = None


class Company(LinkedApiModel):
    name: str | None = None
    urn: str | None = None
    public_url: str | None = None
    description: str | None = None
    location: str | None = None
    headquarters: str | None = None
    industry: str | None = None
    specialties: str | None = None
    website: str | None = None
    employees_count: int | None = None
    year_founded: int | None = None
    logo_url: str | None = None
    employees: list[StCompanyEmployee] | None = None
    dms: list[StCompanyDm] | None = None
    posts: list[Post] | None = None
    jobs: list[SearchJobResult] | None = None


class BaseFetchCompanyParams(BaseActionParams):
    company_url: str
    retrieve_employees: bool | None = None
    retrieve_dms: bool | None = Field(default=None, alias="retrieveDMs")
    retrieve_posts: bool | None = None
    retrieve_jobs: bool | None = None


class BaseFetchCompanyParamsWide(BaseFetchCompanyParams):
    retrieve_employees: Literal[True] = True
    retrieve_dms: Literal[True] = Field(default=True, alias="retrieveDMs")
    retrieve_posts: Literal[True] = True
    retrieve_jobs: Literal[True] = True


class StCompanyEmployeesFilter(LinkedApiModel):
    first_name: str | None = None
    last_name: str | None = None
    position: str | None = None
    locations: list[str] | None = None
    industries: list[str] | None = None
    schools: list[str] | None = None
    connection_degrees: list[ConnectionDegree] | None = None


class StCompanyEmployeesRetrievalConfig(LimitParams):
    filter: StCompanyEmployeesFilter | None = None


class CompanyJobsRetrievalConfig(LimitParams):
    """What retrieve_jobs reads. "include_subsidiaries" widens the search to the employer family
    LinkedIn groups with the company - for Microsoft, that includes GitHub - so a job may name
    another company; read each job's "company_name"."""

    location: str | None = None
    include_subsidiaries: bool | None = None
    date_posted: JobDatePosted | None = None


class FetchCompanyParams(BaseFetchCompanyParams):
    employees_retrieval_config: StCompanyEmployeesRetrievalConfig | None = None
    dms_retrieval_config: LimitParams | None = Field(default=None, alias="dmsRetrievalConfig")
    posts_retrieval_config: LimitSinceParams | None = None
    jobs_retrieval_config: CompanyJobsRetrievalConfig | None = None


FetchCompanyResult: TypeAlias = Company


class FollowCompanyParams(BaseActionParams):
    company_url: str


class UnfollowCompanyParams(BaseActionParams):
    company_url: str


class NvCompanyEmployee(LinkedApiModel):
    name: str | None = None
    urn: str | None = None
    hashed_url: str | None = None
    position: str | None = None
    location: str | None = None
    avatar_url: str | None = None
    viewer_state: PersonViewerState | None = None


class NvCompanyDm(LinkedApiModel):
    name: str | None = None
    urn: str | None = None
    hashed_url: str | None = None
    position: str | None = None
    location: str | None = None
    avatar_url: str | None = None
    country_code: str | None = None
    viewer_state: PersonViewerState | None = None


class NvCompany(LinkedApiModel):
    name: str | None = None
    urn: str | None = None
    public_url: str | None = None
    description: str | None = None
    location: str | None = None
    headquarters: str | None = None
    industry: str | None = None
    website: str | None = None
    employees_count: int | None = None
    year_founded: int | None = None
    logo_url: str | None = None
    employees: list[NvCompanyEmployee] | None = None
    dms: list[NvCompanyDm] | None = None


class NvBaseFetchCompanyParams(BaseActionParams):
    company_hashed_url: str
    retrieve_employees: bool | None = None
    retrieve_dms: bool | None = Field(default=None, alias="retrieveDMs")


class NvBaseFetchCompanyParamsWide(NvBaseFetchCompanyParams):
    retrieve_employees: Literal[True] = True
    retrieve_dms: Literal[True] = Field(default=True, alias="retrieveDMs")


class NvCompanyEmployeeFilter(LinkedApiModel):
    first_name: str | None = None
    last_name: str | None = None
    positions: list[str] | None = None
    locations: list[str] | None = None
    industries: list[str] | None = None
    schools: list[str] | None = None
    years_of_experiences: list[YearsOfExperience] | None = None
    connection_degrees: list[NvConnectionDegreeFilter] | None = None


class NvCompanyEmployeeRetrievalConfig(LimitParams):
    filter: NvCompanyEmployeeFilter | None = None


class NvFetchCompanyParams(NvBaseFetchCompanyParams):
    employees_retrieval_config: NvCompanyEmployeeRetrievalConfig | None = None
    dms_retrieval_config: LimitParams | None = Field(default=None, alias="dmsRetrievalConfig")


NvFetchCompanyResult: TypeAlias = NvCompany
