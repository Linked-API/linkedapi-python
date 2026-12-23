from __future__ import annotations

from typing import Any, overload
from urllib.parse import quote, urlencode

from linkedapi.config import LinkedApiConfig
from linkedapi.errors import LinkedApiError
from linkedapi.http import HttpClient, LinkedApiHttpClient
from linkedapi.mappers import MappedResponse
from linkedapi.operations import (
    AcceptInvitation,
    ArchiveJob,
    CheckConnectionStatus,
    CommentOnPost,
    CreatePost,
    CreateRepost,
    CustomWorkflow,
    DeleteTrackedJob,
    EndorsePersonSkill,
    EndorsePersonSkills,
    FetchCompany,
    FetchJob,
    FetchPerson,
    FetchPost,
    FindPersonByEmail,
    FindPersonEmail,
    FollowCompany,
    FollowPerson,
    IgnoreInvitation,
    ManageConversation,
    NvCreateList,
    NvCreateSavedSearch,
    NvDeleteList,
    NvDeleteSavedSearch,
    NvFetchCompany,
    NvFetchPerson,
    NvManageConversation,
    NvRemoveAccountFromList,
    NvRemoveLeadFromList,
    NvRenameList,
    NvRetrieveAlerts,
    NvRetrieveListAccounts,
    NvRetrieveListLeads,
    NvRetrieveLists,
    NvRetrieveSavedSearches,
    NvRetrieveThreads,
    NvSaveAccount,
    NvSaveLead,
    NvSearchCompanies,
    NvSearchPeople,
    NvSendMessage,
    NvSyncConversation,
    NvSyncInbox,
    NvUnsaveAccount,
    NvUnsaveLead,
    RcArchiveProject,
    RcCreateProject,
    RcFetchPerson,
    RcRenameProject,
    RcRetrieveProjectCandidates,
    RcRetrieveProjects,
    RcSaveToProject,
    RcSearchPeople,
    RcSendMessage,
    RcSyncInbox,
    ReactToComment,
    ReactToPost,
    RemoveConnection,
    ReplyToComment,
    RetrieveConnections,
    RetrieveFeed,
    RetrieveInvitations,
    RetrievePendingRequests,
    RetrievePerformance,
    RetrieveProfileViewers,
    RetrieveSavedPosts,
    RetrieveSSI,
    RetrieveThreads,
    RetrieveTrackedJobs,
    SaveJob,
    SavePost,
    SearchCompanies,
    SearchJobs,
    SearchPeople,
    SearchPosts,
    SendConnectionRequest,
    SendMessage,
    SetJobStage,
    SyncConversation,
    SyncInbox,
    SyncNetwork,
    UnarchiveJob,
    UnfollowCompany,
    UnfollowPerson,
    UnsaveJob,
    UnsavePost,
    UpdateProfileAbout,
    UpdateProfileIntro,
    WithdrawConnectionRequest,
    WithdrawConnectionRequests,
)
from linkedapi.types import AccountInfo, LinkedApiActionError, LinkedApiResponse, serialize_value
from linkedapi.types.message import (
    ConversationPollRequest,
    ConversationPollResult,
    InboxMessage,
    InboxPersonPollRequest,
    InboxPersonPollResult,
    InboxPollRequest,
)
from linkedapi.types.network import NetworkEvent, NetworkPollRequest
from linkedapi.types.signals import (
    CreateSignalParams,
    GetSignalsParams,
    Signal,
    SignalEvent,
    SignalIdParams,
    SignalPollRequest,
)
from linkedapi.types.statistics import ApiUsageAction, ApiUsageParams


class LinkedApi:
    """Official synchronous Python SDK for Linked API."""

    def __init__(self, config: LinkedApiConfig | HttpClient[Any]) -> None:
        self.http_client = (
            config
            if isinstance(config, HttpClient)
            else LinkedApiHttpClient(config, config.client, config.base_url)
        )

        self.custom_workflow = CustomWorkflow(self.http_client)
        self.send_message = SendMessage(self.http_client)
        self.sync_conversation = SyncConversation(self.http_client)
        self.sync_inbox = SyncInbox(self.http_client)
        self.sync_network = SyncNetwork(self.http_client)
        self.manage_conversation = ManageConversation(self.http_client)
        self.retrieve_threads = RetrieveThreads(self.http_client)
        self.check_connection_status = CheckConnectionStatus(self.http_client)
        self.send_connection_request = SendConnectionRequest(self.http_client)
        self.withdraw_connection_request = WithdrawConnectionRequest(self.http_client)
        self.withdraw_connection_requests = WithdrawConnectionRequests(self.http_client)
        self.accept_invitation = AcceptInvitation(self.http_client)
        self.ignore_invitation = IgnoreInvitation(self.http_client)
        self.retrieve_pending_requests = RetrievePendingRequests(self.http_client)
        self.retrieve_invitations = RetrieveInvitations(self.http_client)
        self.retrieve_connections = RetrieveConnections(self.http_client)
        self.remove_connection = RemoveConnection(self.http_client)
        self.search_companies = SearchCompanies(self.http_client)
        self.search_people = SearchPeople(self.http_client)
        self.search_jobs = SearchJobs(self.http_client)
        self.search_posts = SearchPosts(self.http_client)
        self.fetch_company = FetchCompany(self.http_client)
        self.fetch_person = FetchPerson(self.http_client)
        self.find_person_email = FindPersonEmail(self.http_client)
        self.find_person_by_email = FindPersonByEmail(self.http_client)
        self.endorse_person_skill = EndorsePersonSkill(self.http_client)
        self.endorse_person_skills = EndorsePersonSkills(self.http_client)
        self.follow_person = FollowPerson(self.http_client)
        self.unfollow_person = UnfollowPerson(self.http_client)
        self.follow_company = FollowCompany(self.http_client)
        self.unfollow_company = UnfollowCompany(self.http_client)
        self.fetch_post = FetchPost(self.http_client)
        self.fetch_job = FetchJob(self.http_client)
        self.retrieve_tracked_jobs = RetrieveTrackedJobs(self.http_client)
        self.save_job = SaveJob(self.http_client)
        self.unsave_job = UnsaveJob(self.http_client)
        self.set_job_stage = SetJobStage(self.http_client)
        self.archive_job = ArchiveJob(self.http_client)
        self.unarchive_job = UnarchiveJob(self.http_client)
        self.delete_tracked_job = DeleteTrackedJob(self.http_client)
        self.react_to_post = ReactToPost(self.http_client)
        self.comment_on_post = CommentOnPost(self.http_client)
        self.react_to_comment = ReactToComment(self.http_client)
        self.reply_to_comment = ReplyToComment(self.http_client)
        self.create_post = CreatePost(self.http_client)
        self.create_repost = CreateRepost(self.http_client)
        self.retrieve_feed = RetrieveFeed(self.http_client)
        self.retrieve_saved_posts = RetrieveSavedPosts(self.http_client)
        self.save_post = SavePost(self.http_client)
        self.unsave_post = UnsavePost(self.http_client)
        self.retrieve_ssi = RetrieveSSI(self.http_client)
        self.retrieve_performance = RetrievePerformance(self.http_client)
        self.retrieve_profile_viewers = RetrieveProfileViewers(self.http_client)
        self.update_profile_intro = UpdateProfileIntro(self.http_client)
        self.update_profile_about = UpdateProfileAbout(self.http_client)
        self.nv_send_message = NvSendMessage(self.http_client)
        self.nv_sync_conversation = NvSyncConversation(self.http_client)
        self.nv_sync_inbox = NvSyncInbox(self.http_client)
        self.nv_manage_conversation = NvManageConversation(self.http_client)
        self.nv_retrieve_threads = NvRetrieveThreads(self.http_client)
        self.nv_retrieve_alerts = NvRetrieveAlerts(self.http_client)
        self.nv_retrieve_lists = NvRetrieveLists(self.http_client)
        self.nv_delete_list = NvDeleteList(self.http_client)
        self.nv_create_list = NvCreateList(self.http_client)
        self.nv_delete_saved_search = NvDeleteSavedSearch(self.http_client)
        self.nv_create_saved_search = NvCreateSavedSearch(self.http_client)
        self.nv_retrieve_saved_searches = NvRetrieveSavedSearches(self.http_client)
        self.nv_rename_list = NvRenameList(self.http_client)
        self.nv_remove_account_from_list = NvRemoveAccountFromList(self.http_client)
        self.nv_remove_lead_from_list = NvRemoveLeadFromList(self.http_client)
        self.nv_retrieve_list_accounts = NvRetrieveListAccounts(self.http_client)
        self.nv_retrieve_list_leads = NvRetrieveListLeads(self.http_client)
        self.nv_unsave_account = NvUnsaveAccount(self.http_client)
        self.nv_save_account = NvSaveAccount(self.http_client)
        self.nv_unsave_lead = NvUnsaveLead(self.http_client)
        self.nv_save_lead = NvSaveLead(self.http_client)
        self.nv_search_companies = NvSearchCompanies(self.http_client)
        self.nv_search_people = NvSearchPeople(self.http_client)
        self.nv_fetch_company = NvFetchCompany(self.http_client)
        self.nv_fetch_person = NvFetchPerson(self.http_client)

        self.rc_archive_project = RcArchiveProject(self.http_client)
        self.rc_create_project = RcCreateProject(self.http_client)
        self.rc_fetch_person = RcFetchPerson(self.http_client)
        self.rc_rename_project = RcRenameProject(self.http_client)
        self.rc_retrieve_project_candidates = RcRetrieveProjectCandidates(self.http_client)
        self.rc_retrieve_projects = RcRetrieveProjects(self.http_client)
        self.rc_save_to_project = RcSaveToProject(self.http_client)
        self.rc_search_people = RcSearchPeople(self.http_client)
        self.rc_send_message = RcSendMessage(self.http_client)
        self.rc_sync_inbox = RcSyncInbox(self.http_client)

        self.operations = [
            self.custom_workflow,
            self.send_message,
            self.sync_conversation,
            self.sync_inbox,
            self.sync_network,
            self.manage_conversation,
            self.retrieve_threads,
            self.check_connection_status,
            self.send_connection_request,
            self.withdraw_connection_request,
            self.withdraw_connection_requests,
            self.accept_invitation,
            self.ignore_invitation,
            self.retrieve_pending_requests,
            self.retrieve_invitations,
            self.retrieve_connections,
            self.remove_connection,
            self.search_companies,
            self.search_people,
            self.search_jobs,
            self.search_posts,
            self.fetch_company,
            self.fetch_person,
            self.find_person_email,
            self.find_person_by_email,
            self.endorse_person_skill,
            self.endorse_person_skills,
            self.follow_person,
            self.unfollow_person,
            self.follow_company,
            self.unfollow_company,
            self.fetch_post,
            self.fetch_job,
            self.retrieve_tracked_jobs,
            self.save_job,
            self.unsave_job,
            self.set_job_stage,
            self.archive_job,
            self.unarchive_job,
            self.delete_tracked_job,
            self.react_to_post,
            self.comment_on_post,
            self.react_to_comment,
            self.reply_to_comment,
            self.create_post,
            self.create_repost,
            self.retrieve_feed,
            self.retrieve_saved_posts,
            self.save_post,
            self.unsave_post,
            self.retrieve_ssi,
            self.retrieve_performance,
            self.retrieve_profile_viewers,
            self.update_profile_intro,
            self.update_profile_about,
            self.nv_send_message,
            self.nv_sync_conversation,
            self.nv_sync_inbox,
            self.nv_manage_conversation,
            self.nv_retrieve_threads,
            self.nv_retrieve_alerts,
            self.nv_retrieve_lists,
            self.nv_delete_list,
            self.nv_create_list,
            self.nv_delete_saved_search,
            self.nv_create_saved_search,
            self.nv_retrieve_saved_searches,
            self.nv_rename_list,
            self.nv_remove_account_from_list,
            self.nv_remove_lead_from_list,
            self.nv_retrieve_list_accounts,
            self.nv_retrieve_list_leads,
            self.nv_unsave_account,
            self.nv_save_account,
            self.nv_unsave_lead,
            self.nv_save_lead,
            self.nv_search_companies,
            self.nv_search_people,
            self.nv_fetch_company,
            self.nv_fetch_person,
            self.rc_archive_project,
            self.rc_create_project,
            self.rc_fetch_person,
            self.rc_rename_project,
            self.rc_retrieve_project_candidates,
            self.rc_retrieve_projects,
            self.rc_save_to_project,
            self.rc_search_people,
            self.rc_send_message,
            self.rc_sync_inbox,
        ]

    def poll_conversations(
        self,
        conversations: list[ConversationPollRequest],
    ) -> MappedResponse[list[ConversationPollResult]]:
        """Poll previously synced standard or Sales Navigator conversations.

        Deprecated: legacy, kept working for existing integrations. Use ``poll_inbox`` with
        ``InboxPersonPollRequest(person_url=...)``: it returns the same history together with the
        messages the inbox captured, and does not fail for people whose history was never loaded.
        """

        try:
            response = self.http_client.post("/conversations/poll", serialize_value(conversations))
            if response.success and response.result is not None:
                return MappedResponse(
                    data=[ConversationPollResult.model_validate(item) for item in response.result],
                    errors=[],
                )
            return MappedResponse(
                data=None,
                errors=[
                    LinkedApiActionError(
                        type=response.error.type if response.error else "",
                        message=response.error.message if response.error else "",
                    ),
                ],
            )
        except LinkedApiError as error:
            if error.type == "conversationsNotSynced":
                return MappedResponse(
                    data=None,
                    errors=[LinkedApiActionError(type=error.type, message=error.message)],
                )
            raise

    @overload
    def poll_inbox(  # type: ignore[overload-overlap]
        self,
        request: InboxPersonPollRequest,
    ) -> MappedResponse[InboxPersonPollResult]: ...

    @overload
    def poll_inbox(
        self,
        request: InboxPollRequest | None = None,
    ) -> MappedResponse[list[InboxMessage]]: ...

    def poll_inbox(
        self,
        request: InboxPollRequest | None = None,
    ) -> MappedResponse[list[InboxMessage]] | MappedResponse[InboxPersonPollResult]:
        """Read the monitored standard, Sales Navigator or Recruiter Lite inbox, newest first.

        Without ``person_url`` the data is the list of inbox messages across every conversation.
        With ``person_url`` (use ``InboxPersonPollRequest``) the data is the whole known
        conversation with that person: the messages the inbox captured together with the history
        loaded by ``sync_conversation`` / ``nv_sync_conversation``, each message once, plus
        ``threads`` with ``history_from`` and ``history_complete``.
        person_url also accepts a Recruiter profile URL (https://www.linkedin.com/talent/profile/...).
        """

        payload = serialize_value(request) if request is not None else {}
        response = self.http_client.post("/inbox/poll", payload)
        if response.success and response.result is not None:
            if request is not None and request.person_url:
                return MappedResponse(
                    data=InboxPersonPollResult.model_validate(response.result),
                    errors=[],
                )
            messages = response.result.get("messages", [])
            return MappedResponse(
                data=[InboxMessage.model_validate(item) for item in messages],
                errors=[],
            )
        return MappedResponse(
            data=None,
            errors=[
                LinkedApiActionError(
                    type=response.error.type if response.error else "",
                    message=response.error.message if response.error else "",
                ),
            ],
        )

    def poll_network(
        self,
        request: NetworkPollRequest | None = None,
    ) -> MappedResponse[list[NetworkEvent]]:
        """Read the monitored network connection events, newest events first."""

        payload = serialize_value(request) if request is not None else {}
        response = self.http_client.post("/network/poll", payload)
        if response.success and response.result is not None:
            events = response.result.get("events", [])
            return MappedResponse(
                data=[NetworkEvent.model_validate(item) for item in events],
                errors=[],
            )
        return MappedResponse(
            data=None,
            errors=[
                LinkedApiActionError(
                    type=response.error.type if response.error else "",
                    message=response.error.message if response.error else "",
                ),
            ],
        )

    def create_signal(self, params: CreateSignalParams) -> MappedResponse[Signal]:
        """Create a signal: one thing for the account to watch on LinkedIn.

        Creating a signal that already exists on the account returns that signal instead of a
        second one. Raises LinkedApiError "invalidRequestPayload" or "signalLimitReached".
        """

        result = _signal_result(self.http_client.post("/signals", serialize_value(params)))
        return MappedResponse(data=Signal.model_validate(result), errors=[])

    def get_signals(self, params: GetSignalsParams | None = None) -> MappedResponse[list[Signal]]:
        """List the account's signals, optionally only those of one type or status."""

        query = urlencode(serialize_value(params) if params is not None else {})
        result = _signal_result(self.http_client.get(f"/signals?{query}" if query else "/signals"))
        return MappedResponse(
            data=[Signal.model_validate(item) for item in result.get("signals", [])],
            errors=[],
        )

    def get_signal(self, params: SignalIdParams) -> MappedResponse[Signal]:
        """Retrieve one signal. Raises LinkedApiError "signalNotFound"."""

        result = _signal_result(self.http_client.get(_signal_path(params.signal_id)))
        return MappedResponse(data=Signal.model_validate(result), errors=[])

    def pause_signal(self, params: SignalIdParams) -> MappedResponse[Signal]:
        """Pause a signal. A paused signal is not checked; its events stay available.

        Raises LinkedApiError "signalNotFound" or "signalStopped".
        """

        result = _signal_result(self.http_client.post(f"{_signal_path(params.signal_id)}/pause"))
        return MappedResponse(data=Signal.model_validate(result), errors=[])

    def resume_signal(self, params: SignalIdParams) -> MappedResponse[Signal]:
        """Resume a paused signal. Its first check reports what appeared while it was paused, as
        far as LinkedIn still shows it.

        Raises LinkedApiError "signalNotFound", "signalStopped" or "signalLimitReached".
        """

        result = _signal_result(self.http_client.post(f"{_signal_path(params.signal_id)}/resume"))
        return MappedResponse(data=Signal.model_validate(result), errors=[])

    def delete_signal(self, params: SignalIdParams) -> MappedResponse[bool]:
        """Delete a signal. Its checks stop at once; the events it produced stay available
        through poll_signals. Raises LinkedApiError "signalNotFound"."""

        result = _signal_result(self.http_client.delete(_signal_path(params.signal_id)))
        return MappedResponse(data=result.get("deleted") is True, errors=[])

    def poll_signals(
        self,
        request: SignalPollRequest | None = None,
    ) -> MappedResponse[list[SignalEvent]]:
        """Read the events your signals detected, newest first.

        Pass "since": without it every retained event is returned. On each next request pass the
        "detected_at" of the newest event you have, and process each event once by its "id".
        """

        payload = serialize_value(request) if request is not None else {}
        result = _signal_result(self.http_client.post("/signals/poll", payload))
        return MappedResponse(
            data=[SignalEvent.model_validate(item) for item in result.get("events", [])],
            errors=[],
        )

    def get_account_info(self) -> MappedResponse[AccountInfo]:
        """Retrieve basic information about the current LinkedIn account."""

        response = self.http_client.get("/account")
        if response.success and response.result is not None:
            return MappedResponse(data=AccountInfo.model_validate(response.result), errors=[])
        raise LinkedApiError(
            response.error.type if response.error else "httpError",
            response.error.message if response.error else "",
        )

    def get_api_usage(self, params: ApiUsageParams) -> MappedResponse[list[ApiUsageAction]]:
        """Retrieve Linked API action usage statistics for a time period."""

        query_params = urlencode({"start": params.start, "end": params.end})
        response = self.http_client.get(f"/stats/actions?{query_params}")
        if response.success and response.result is not None:
            return MappedResponse(
                data=[ApiUsageAction.model_validate(item) for item in response.result],
                errors=[],
            )
        raise LinkedApiError(
            response.error.type if response.error else "httpError",
            response.error.message if response.error else "",
        )


# Signal ids are opaque ("sigsub-..."), so they are quoted rather than validated.
def _signal_path(signal_id: str) -> str:
    return f"/signals/{quote(signal_id, safe='')}"


def _signal_result(response: LinkedApiResponse[Any]) -> Any:
    if response.success and response.result is not None:
        return response.result
    raise LinkedApiError(
        response.error.type if response.error else "httpError",
        response.error.message if response.error else "",
    )
