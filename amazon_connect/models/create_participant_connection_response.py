from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participant_connect_connection_credentials import (
    ParticipantConnectConnectionCredentials,
    ParticipantConnectConnectionCredentialsDict,
)
from .participant_connect_websocket import ParticipantConnectWebsocket, ParticipantConnectWebsocketDict
from .web_rtc_connection import WebRtcConnection, WebRtcConnectionDict


class CreateParticipantConnectionResponse(SdkBaseModel):
    websocket: Optional[ParticipantConnectWebsocket] = Field(default=UNSET, alias="Websocket")
    connection_credentials: Optional[ParticipantConnectConnectionCredentials] = Field(
        default=UNSET, alias="ConnectionCredentials"
    )
    web_rtc_connection: Optional[WebRtcConnection] = Field(default=UNSET, alias="WebRTCConnection")


class CreateParticipantConnectionResponseDict(TypedDict):
    websocket: NotRequired[ParticipantConnectWebsocketDict]
    connection_credentials: NotRequired[ParticipantConnectConnectionCredentialsDict]
    web_rtc_connection: NotRequired[WebRtcConnectionDict]
