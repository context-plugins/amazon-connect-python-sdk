from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .queue import Queue, QueueDict


class DescribeQueueResponse(SdkBaseModel):
    queue: Optional[Queue] = Field(default=UNSET, alias="Queue")


class DescribeQueueResponseDict(TypedDict):
    queue: NotRequired[QueueDict]
