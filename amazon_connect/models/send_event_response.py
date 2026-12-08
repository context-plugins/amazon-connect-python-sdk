from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendEventResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the response."""

    absolute_time: Optional[str] = Field(default=UNSET, alias="AbsoluteTime")
    """The time when the event was sent. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For example,
    2019-11-08T02:41:28.172Z."""


class SendEventResponseDict(TypedDict):
    id: NotRequired[str]
    absolute_time: NotRequired[str]
