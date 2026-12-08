from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .voiceid_domain_summary import VoiceidDomainSummary, VoiceidDomainSummaryDict


class VoiceidListDomainsResponse(SdkBaseModel):
    domain_summaries: Optional[list[VoiceidDomainSummary]] = Field(default=UNSET, alias="DomainSummaries")
    """A list containing details about each domain in the Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged. Each pagination token expires after 24 hours."""


class VoiceidListDomainsResponseDict(TypedDict):
    domain_summaries: NotRequired[list[VoiceidDomainSummaryDict]]
    next_token: NotRequired[str]
