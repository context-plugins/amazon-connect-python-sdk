from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .queue import Queue, QueueDict


class SearchQueuesResponse(SdkBaseModel):
    queues: Optional[list[Queue]] = Field(default=UNSET, alias="Queues")
    """Information about the queues."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of queues which matched your search query."""


class SearchQueuesResponseDict(TypedDict):
    queues: NotRequired[list[QueueDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
