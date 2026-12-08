from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateQueueResponse(SdkBaseModel):
    queue_arn: Optional[str] = Field(default=UNSET, alias="QueueArn")
    """The Amazon Resource Name (ARN) of the queue."""

    queue_id: Optional[str] = Field(default=UNSET, alias="QueueId")
    """The identifier for the queue."""


class CreateQueueResponseDict(TypedDict):
    queue_arn: NotRequired[str]
    queue_id: NotRequired[str]
