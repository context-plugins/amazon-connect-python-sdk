from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartPosition(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the message or event where to start."""

    absolute_time: Optional[str] = Field(default=UNSET, alias="AbsoluteTime")
    """The time in ISO format where to start. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For example,
    2019-11-08T02:41:28.172Z."""

    most_recent: Optional[int] = Field(default=UNSET, alias="MostRecent")
    """The start position of the most recent message where you want to start."""


class StartPositionDict(TypedDict):
    id: NotRequired[str]
    absolute_time: NotRequired[str]
    most_recent: NotRequired[int]
