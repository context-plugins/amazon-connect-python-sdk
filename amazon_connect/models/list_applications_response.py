from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_summary import ApplicationSummary, ApplicationSummaryDict


class ListApplicationsResponse(SdkBaseModel):
    applications: Optional[list[ApplicationSummary]] = Field(default=UNSET, alias="Applications")
    """The Applications associated with this account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListApplicationsResponseDict(TypedDict):
    applications: NotRequired[list[ApplicationSummaryDict]]
    next_token: NotRequired[str]
