from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fraudster_summary import FraudsterSummary, FraudsterSummaryDict


class ListFraudstersResponse(SdkBaseModel):
    fraudster_summaries: Optional[list[FraudsterSummary]] = Field(default=UNSET, alias="FraudsterSummaries")
    """A list that contains details about each fraudster in the Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged. Each pagination token expires after 24 hours."""


class ListFraudstersResponseDict(TypedDict):
    fraudster_summaries: NotRequired[list[FraudsterSummaryDict]]
    next_token: NotRequired[str]
