from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .speaker_enrollment_job_summary import SpeakerEnrollmentJobSummary, SpeakerEnrollmentJobSummaryDict


class ListSpeakerEnrollmentJobsResponse(SdkBaseModel):
    job_summaries: Optional[list[SpeakerEnrollmentJobSummary]] = Field(default=UNSET, alias="JobSummaries")
    """A list containing details about each specified speaker enrollment job."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged. Each pagination token expires after 24 hours."""


class ListSpeakerEnrollmentJobsResponseDict(TypedDict):
    job_summaries: NotRequired[list[SpeakerEnrollmentJobSummaryDict]]
    next_token: NotRequired[str]
