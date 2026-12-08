from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParticipantConnectWebsocket(SdkBaseModel):
    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The URL of the websocket."""

    connection_expiry: Optional[str] = Field(default=UNSET, alias="ConnectionExpiry")
    """The URL expiration timestamp in ISO date format. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For
    example, 2019-11-08T02:41:28.172Z."""


class ParticipantConnectWebsocketDict(TypedDict):
    url: NotRequired[str]
    connection_expiry: NotRequired[str]
