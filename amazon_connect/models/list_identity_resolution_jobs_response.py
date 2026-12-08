from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_resolution_job import IdentityResolutionJob, IdentityResolutionJobDict


class ListIdentityResolutionJobsResponse(SdkBaseModel):
    identity_resolution_jobs_list: Optional[list[IdentityResolutionJob]] = Field(
        default=UNSET, alias="IdentityResolutionJobsList"
    )
    """A list of Identity Resolution Jobs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListIdentityResolutionJobsResponseDict(TypedDict):
    identity_resolution_jobs_list: NotRequired[list[IdentityResolutionJobDict]]
    next_token: NotRequired[str]
