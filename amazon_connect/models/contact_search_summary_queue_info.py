from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContactSearchSummaryQueueInfo(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the queue."""

    enqueue_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EnqueueTimestamp")
    """The timestamp when the contact was added to the queue."""


class ContactSearchSummaryQueueInfoDict(TypedDict):
    id: NotRequired[str]
    enqueue_timestamp: NotRequired[RFC3339DateTime]
