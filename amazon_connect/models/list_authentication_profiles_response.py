from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_profile_summary import AuthenticationProfileSummary, AuthenticationProfileSummaryDict


class ListAuthenticationProfilesResponse(SdkBaseModel):
    authentication_profile_summary_list: Optional[list[AuthenticationProfileSummary]] = Field(
        default=UNSET, alias="AuthenticationProfileSummaryList"
    )
    """A summary of a given authentication profile."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListAuthenticationProfilesResponseDict(TypedDict):
    authentication_profile_summary_list: NotRequired[list[AuthenticationProfileSummaryDict]]
    next_token: NotRequired[str]
