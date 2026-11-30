from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import SimpleWorkflowMapper
from linkedapi.types import FindPersonEmailParams, FindPersonEmailResult


class FindPersonEmail(Operation[FindPersonEmailParams, FindPersonEmailResult]):
    """Find a person's email address by their LinkedIn URL.

    The address comes from the person's Contact info, from an email-finding provider, or both,
    as ``source`` says (default ``contactInfo``, which is free). Provider lookups are paid with
    enrichment credits: a lookup uses 1 credit only when ``provider_status`` is ``found``. With a
    paid source and no credits, ``execute`` raises ``insufficientEnrichmentCredits``.
    ``require_work_email`` is allowed only with ``contactInfoThenProvider``.

    The action opens the person's profile (one stPersonProfileViews) and, when it needs the
    company's website, their current company page (one stCompanyPageViews).

    Action errors: personNotFound, selfProfileNotAllowed, limitExceeded, unexpectedError.
    See https://linkedapi.io/docs/action-st-find-person-email/
    and https://linkedapi.io/docs/enrichment-credits/
    """

    operation_name = "findPersonEmail"
    mapper = SimpleWorkflowMapper[FindPersonEmailParams, FindPersonEmailResult](
        "st.findPersonEmail", result_model=FindPersonEmailResult
    )
