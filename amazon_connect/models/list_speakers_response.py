from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .speaker_summary import SpeakerSummary, SpeakerSummaryDict


class ListSpeakersResponse(SdkBaseModel):
    speaker_summaries: Optional[list[SpeakerSummary]] = Field(default=UNSET, alias="SpeakerSummaries")
    """A list containing details about each speaker in the Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged. Each pagination token expires after 24 hours."""


class ListSpeakersResponseDict(TypedDict):
    speaker_summaries: NotRequired[list[SpeakerSummaryDict]]
    next_token: NotRequired[str]
