from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_summary import SecurityProfileSummary, SecurityProfileSummaryDict


class ListSecurityProfilesResponse(SdkBaseModel):
    security_profile_summary_list: Optional[list[SecurityProfileSummary]] = Field(
        default=UNSET, alias="SecurityProfileSummaryList"
    )
    """Information about the security profiles."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListSecurityProfilesResponseDict(TypedDict):
    security_profile_summary_list: NotRequired[list[SecurityProfileSummaryDict]]
    next_token: NotRequired[str]
