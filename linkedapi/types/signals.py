from __future__ import annotations

from typing import Any, Literal

from pydantic import ConfigDict, Field

from linkedapi.types.base import LinkedApiModel, to_camel
from linkedapi.types.jobs import (
    JobEmploymentType,
    JobExperienceLevel,
    JobPreferenceEmploymentType,
    JobPreferenceExperienceLevel,
    JobWorkplaceType,
    SearchJobResult,
)
from linkedapi.types.nv_alerts import NvAlert
from linkedapi.types.post import PostAuthor, PostComment, ReactionType
from linkedapi.types.profile_viewers import ProfileViewer
from linkedapi.types.search_posts import (
    PostSearchContentType,
    PostSearchPostedBy,
    SearchPostResult,
    SearchPostsCompanyFilterEntry,
    SearchPostsPersonFilterEntry,
)

SignalType = Literal[
    "personPosts",
    "companyPosts",
    "postSearch",
    "postEngagement",
    "network",
    "profileViewers",
    "listAlerts",
    "jobSearch",
]
SignalStatus = Literal["active", "paused", "stopped"]
SignalStoppedReason = Literal[
    "targetNotFound",
    "watchPeriodEnded",
    "noSalesNavigator",
    "listTooLarge",
    "criteriaNotSupported",
]
SignalEventType = Literal[
    "postPublished",
    "postFound",
    "commentAdded",
    "reactionAdded",
    "profileViewed",
    "connectionAccepted",
    "connectionAdded",
    "connectionRequestReceived",
    "alertPublished",
    "jobPosted",
]


class SignalPostSearchFilter(LinkedApiModel):
    """The filters a "postSearch" signal accepts: the content search filters other than sort,
    date and author."""

    content_type: PostSearchContentType | None = None
    posted_by: list[PostSearchPostedBy] | None = None
    mentioning_members: list[SearchPostsPersonFilterEntry] | None = None
    mentioning_companies: list[SearchPostsCompanyFilterEntry] | None = None
    author_companies: list[SearchPostsCompanyFilterEntry] | None = None
    author_industries: list[str] | None = None


class SignalJobFilter(LinkedApiModel):
    """The filters a "jobSearch" signal accepts: the classic jobs-search filters other than
    "date_posted", which the signal's own check interval replaces.

    Unknown fields are refused rather than ignored, which is what the API does with the same body:
    a misspelled filter field would otherwise be dropped in silence and the signal would report
    every new job. It is also what tells this filter apart from a "postSearch" one in
    CreateSignalParams, where both arrive in the same field.
    """

    # Keep extra="forbid". It is what makes the union in CreateSignalParams.filter decide:
    # with the repo default a jobs filter would validate as an EMPTY post filter, and the
    # signal would be created matching every job on LinkedIn.
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True, extra="forbid")

    location: str | None = None
    experience_levels: list[JobExperienceLevel] | None = None
    employment_types: list[JobEmploymentType] | None = None
    workplace_types: list[JobWorkplaceType] | None = None
    companies: list[str] | None = None
    industries: list[str] | None = None
    job_functions: list[str] | None = None
    easy_apply: bool | None = None
    has_verifications: bool | None = None
    under_10_applicants: bool | None = None
    in_your_network: bool | None = None
    fair_chance_employer: bool | None = None


class SignalJobPreferences(LinkedApiModel):
    """The preferences a "jobSearch" signal accepts: the AI jobs-search preferences other than
    "date_posted". Unknown fields are refused, as they are for SignalJobFilter."""

    # Keep extra="forbid", for the reason given on SignalJobFilter: it is the union, not taste.
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True, extra="forbid")

    experience_levels: list[JobPreferenceExperienceLevel] | None = None
    employment_types: list[JobPreferenceEmploymentType] | None = None
    companies: list[str] | None = None
    remote: bool | None = None
    easy_apply: bool | None = None
    under_10_applicants: bool | None = None
    in_your_network: bool | None = None
    keywords: list[str] | None = None


class SignalPreviousReport(LinkedApiModel):
    event_id: str | None = None
    reported_at: str | None = None


class CreateSignalParams(LinkedApiModel):
    """A signal to create. The "type" decides the target field.

    "personPosts" takes "person_url", "companyPosts" takes "company_url", "postSearch" takes
    "term" (a phrase or a list of up to three) and an optional "filter", "postEngagement" takes
    "post_url" or "my_posts=True", "listAlerts" takes "list_id" (the id of one of the account's
    own Sales Navigator lists, as nv_retrieve_lists returns it), and "network" and
    "profileViewers" take none, and "jobSearch" takes "term", "location" and either "filter" or
    "preferences" - the criteria st.searchJobs takes other than "date_posted", with at least one
    of the three present. "label" is your own identifier, up to 64 characters, returned with the
    signal and every event it produces.
    """

    type: SignalType
    label: str | None = Field(default=None, max_length=64)
    person_url: str | None = None
    company_url: str | None = None
    post_url: str | None = None
    my_posts: Literal[True] | None = None
    term: str | list[str] | None = None
    # A jobs filter is tried first: it refuses fields it does not know, so a content-search filter
    # falls through to SignalPostSearchFilter instead of both matching an all-optional model.
    filter: SignalJobFilter | SignalPostSearchFilter | None = None
    list_id: str | None = Field(default=None, pattern=r"^[1-9]\d*$")
    location: str | None = None
    preferences: SignalJobPreferences | None = None


class GetSignalsParams(LinkedApiModel):
    type: SignalType | None = None
    status: SignalStatus | None = None


class SignalIdParams(LinkedApiModel):
    signal_id: str


class SignalPollRequest(LinkedApiModel):
    """Pass "since" as the "detected_at" of the newest event you have; without it every
    retained event is returned."""

    since: str | None = None
    signal_id: str | None = None
    signal_type: SignalType | None = None
    event_type: SignalEventType | None = None


class Signal(LinkedApiModel):
    id: str | None = None
    type: SignalType | str | None = None
    label: str | None = None
    status: SignalStatus | str | None = None
    # Why Linked API stopped the signal; None unless status is "stopped".
    stopped_reason: SignalStoppedReason | str | None = None
    created_at: str | None = None
    baseline_at: str | None = None
    last_checked_at: str | None = None
    next_check_at: str | None = None
    person_url: str | None = None
    company_url: str | None = None
    post_url: str | None = None
    my_posts: bool | None = None
    term: str | list[str] | None = None
    filter: dict[str, Any] | None = None
    list_id: str | None = None


class SignalComment(PostComment):
    parent_comment_urn: str | None = None


class SignalReaction(LinkedApiModel):
    actor: PostAuthor | None = None
    type: ReactionType | str | None = None


class SignalEvent(LinkedApiModel):
    """One event a signal detected. Which subject fields are set depends on "type": "post" for
    postPublished and postFound, "post_url" with "comment" or "reaction", "viewer" for
    profileViewed, "person_urn" with "person_url" for the connection events, "job" with
    "is_reposted" and "previous_report" for jobPosted, and "alert" with
    "subject_urn" and "subject_hashed_url" for alertPublished. "alert" is the alert exactly as
    nv_retrieve_alerts returns it; "subject_urn" ("urn:li:member:<id>" or
    "urn:li:organization:<id>") and "subject_hashed_url" are in the forms nv_retrieve_list_leads
    and nv_retrieve_list_accounts return."""

    id: str | None = None
    signal_id: str | None = None
    signal_type: SignalType | str | None = None
    label: str | None = None
    type: SignalEventType | str | None = None
    # When Linked API recorded the event, not when it happened on LinkedIn.
    detected_at: str | None = None
    post: SearchPostResult | None = None
    post_url: str | None = None
    comment: SignalComment | None = None
    reaction: SignalReaction | None = None
    viewer: ProfileViewer | None = None
    person_urn: str | None = None
    person_url: str | None = None
    alert: NvAlert | None = None
    subject_urn: str | None = None
    subject_hashed_url: str | None = None
    # "job" is the job exactly as search_jobs returns it; "is_reposted" and "previous_report" are
    # Linked API's own observation across time and are set on every jobPosted event.
    job: SearchJobResult | None = None
    is_reposted: bool | None = None
    previous_report: SignalPreviousReport | None = None
