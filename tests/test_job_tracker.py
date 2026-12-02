from __future__ import annotations

from typing import Any

import pytest
from conftest import FakeHttpClient

from linkedapi import (
    ArchiveJobParams,
    CompanyJobsRetrievalConfig,
    DeleteTrackedJobParams,
    FetchCompanyParams,
    LinkedApi,
    RetrieveTrackedJobsParams,
    SaveJobParams,
    SetJobStageParams,
    UnarchiveJobParams,
    UnsaveJobParams,
)

JOB_URL = "https://www.linkedin.com/jobs/view/4416248954/"
COMPANY_URL = "https://www.linkedin.com/company/microsoft"


def queue_completion(fake_http_client: FakeHttpClient, completion: dict[str, object]) -> None:
    fake_http_client.queue_response(result={"workflowId": "wf1", "workflowStatus": "pending"})
    fake_http_client.queue_response(
        result={"workflowStatus": "completed", "completion": completion}
    )


@pytest.mark.parametrize(
    "operation_name, action_type, params, expected",
    [
        ("save_job", "st.saveJob", SaveJobParams(job_url=JOB_URL), {"jobUrl": JOB_URL}),
        ("unsave_job", "st.unsaveJob", UnsaveJobParams(job_url=JOB_URL), {"jobUrl": JOB_URL}),
        (
            "set_job_stage",
            "st.setJobStage",
            SetJobStageParams(job_url=JOB_URL, stage="applied", current_stage="saved"),
            {"jobUrl": JOB_URL, "stage": "applied", "currentStage": "saved"},
        ),
        (
            "archive_job",
            "st.archiveJob",
            ArchiveJobParams(job_url=JOB_URL),
            {"jobUrl": JOB_URL},
        ),
        (
            "unarchive_job",
            "st.unarchiveJob",
            UnarchiveJobParams(job_url=JOB_URL, stage="saved"),
            {"jobUrl": JOB_URL, "stage": "saved"},
        ),
        (
            "delete_tracked_job",
            "st.deleteTrackedJob",
            DeleteTrackedJobParams(job_url=JOB_URL, current_stage="archived"),
            {"jobUrl": JOB_URL, "currentStage": "archived"},
        ),
    ],
)
def test_tracker_mutations_submit_their_root_action(
    fake_http_client: FakeHttpClient,
    operation_name: str,
    action_type: str,
    params: Any,
    expected: dict[str, Any],
) -> None:
    sdk = LinkedApi(fake_http_client)
    operation = getattr(sdk, operation_name)
    queue_completion(fake_http_client, {"actionType": action_type, "success": True})

    started = operation.execute(params)
    result = operation.result(started.workflow_id)

    assert fake_http_client.calls[0][2] == {"actionType": action_type, **expected}
    assert result.data is None
    assert result.errors == []


def test_tracker_errors_reach_the_caller(fake_http_client: FakeHttpClient) -> None:
    sdk = LinkedApi(fake_http_client)
    error = {"type": "trackerTooLarge", "message": "Fixture error"}
    queue_completion(
        fake_http_client, {"actionType": "st.saveJob", "success": False, "error": error}
    )

    started = sdk.save_job.execute(SaveJobParams(job_url=JOB_URL))
    result = sdk.save_job.result(started.workflow_id)

    assert result.data is None
    assert [item.type for item in result.errors] == ["trackerTooLarge"]


def test_retrieve_tracked_jobs_keeps_an_unstamped_job_unstamped(
    fake_http_client: FakeHttpClient,
) -> None:
    sdk = LinkedApi(fake_http_client)
    items = [
        {
            "jobId": "4416248954",
            "urn": "urn:li:fsd_jobPosting:4416248954",
            "jobUrl": JOB_URL,
            "title": "Backend Engineer",
            "companyName": "Example",
            "location": "United States",
            "workplaceType": "remote",
            "postedDate": "2026-11-30T00:00:00.000Z",
            "markedAppliedDate": "2026-12-01T00:00:00.000Z",
        },
        {
            "jobId": "4416248955",
            "urn": None,
            "jobUrl": "https://www.linkedin.com/jobs/view/4416248955/",
            "title": "Platform Engineer",
            "companyName": None,
            "location": None,
            "workplaceType": None,
            "postedDate": None,
            "markedAppliedDate": None,
        },
    ]
    queue_completion(
        fake_http_client,
        {"actionType": "st.retrieveTrackedJobs", "success": True, "data": items},
    )

    started = sdk.retrieve_tracked_jobs.execute(
        RetrieveTrackedJobsParams(stage="applied", limit=25)
    )
    result = sdk.retrieve_tracked_jobs.result(started.workflow_id)

    assert fake_http_client.calls[0][2] == {
        "actionType": "st.retrieveTrackedJobs",
        "stage": "applied",
        "limit": 25,
    }
    assert result.data is not None
    assert [job.marked_applied_date for job in result.data] == [
        "2026-12-01T00:00:00.000Z",
        None,
    ]


def test_fetch_company_asks_for_jobs_and_returns_them(fake_http_client: FakeHttpClient) -> None:
    sdk = LinkedApi(fake_http_client)
    jobs = [
        {
            "jobId": "4416248954",
            "urn": None,
            "jobUrl": JOB_URL,
            "title": "Backend Engineer",
            "companyName": "GitHub",
            "location": "United States",
            "workplaceType": "remote",
            "postedDate": "3d",
            "salary": None,
            "easyApply": False,
            "isPromoted": False,
            "isSimilarMatch": False,
        }
    ]
    queue_completion(
        fake_http_client,
        {
            "actionType": "st.openCompanyPage",
            "success": True,
            "data": {
                "name": "Microsoft",
                "then": [{"actionType": "st.retrieveCompanyJobs", "success": True, "data": jobs}],
            },
        },
    )

    started = sdk.fetch_company.execute(
        FetchCompanyParams(
            company_url=COMPANY_URL,
            retrieve_jobs=True,
            jobs_retrieval_config=CompanyJobsRetrievalConfig(
                limit=10, include_subsidiaries=True, date_posted="pastWeek"
            ),
        )
    )
    result = sdk.fetch_company.result(started.workflow_id)

    assert fake_http_client.calls[0][2] == {
        "actionType": "st.openCompanyPage",
        "basicInfo": True,
        "companyUrl": COMPANY_URL,
        "then": [
            {
                "actionType": "st.retrieveCompanyJobs",
                "limit": 10,
                "includeSubsidiaries": True,
                "datePosted": "pastWeek",
            }
        ],
    }
    assert result.data is not None
    assert result.data.jobs is not None
    assert result.data.jobs[0].company_name == "GitHub"
    assert result.data.jobs[0].posted_date == "3d"
