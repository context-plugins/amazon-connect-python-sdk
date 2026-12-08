from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .queue_summary import QueueSummary, QueueSummaryDict


class ListQueuesResponse(SdkBaseModel):
    queue_summary_list: Optional[list[QueueSummary]] = Field(default=UNSET, alias="QueueSummaryList")
    """Information about the queues."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListQueuesResponseDict(TypedDict):
    queue_summary_list: NotRequired[list[QueueSummaryDict]]
    next_token: NotRequired[str]
