from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListFraudsterRegistrationJobsRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the fraudster registration Jobs."""

    job_status: Optional[str] = Field(default=UNSET, alias="JobStatus")
    """Provides the status of your fraudster registration job."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results that are returned per call. You can use NextToken to obtain more pages of results.
    The default is 100; the maximum allowed page size is also 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged. Each pagination token expires after 24 hours."""


class ListFraudsterRegistrationJobsRequestDict(TypedDict):
    domain_id: str
    job_status: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
