from __future__ import annotations

from linkedapi.core import Operation
from linkedapi.mappers import SimpleWorkflowMapper
from linkedapi.types import FindPersonByEmailParams, FindPersonByEmailResult


class FindPersonByEmail(Operation[FindPersonByEmailParams, FindPersonByEmailResult]):
    """Find the LinkedIn profile URL of the person behind an email address.

    The lookup uses 10 enrichment credits only when a profile is found (``provider_status`` is
    ``found``); otherwise ``person_url`` is None and nothing is charged. With fewer than 10
    credits, ``execute`` raises ``insufficientEnrichmentCredits``. It opens no LinkedIn page and
    counts against no account limit. To read the profile, pass ``person_url`` to ``fetch_person``.

    See https://linkedapi.io/docs/action-st-find-person-by-email/
    and https://linkedapi.io/docs/enrichment-credits/
    """

    operation_name = "findPersonByEmail"
    mapper = SimpleWorkflowMapper[FindPersonByEmailParams, FindPersonByEmailResult](
        "st.findPersonByEmail", result_model=FindPersonByEmailResult
    )
