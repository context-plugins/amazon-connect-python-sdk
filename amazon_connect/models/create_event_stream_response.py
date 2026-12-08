from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateEventStreamResponse(SdkBaseModel):
    event_stream_arn: str = Field(alias="EventStreamArn")
    """A unique identifier for the event stream."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class CreateEventStreamResponseDict(TypedDict):
    event_stream_arn: str
    tags: NotRequired[dict[str, str]]
