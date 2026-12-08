from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebRtcMediaPlacement(SdkBaseModel):
    audio_host_url: Optional[str] = Field(default=UNSET, alias="AudioHostUrl")
    """The audio host URL."""

    audio_fallback_url: Optional[str] = Field(default=UNSET, alias="AudioFallbackUrl")
    """The audio fallback URL."""

    signaling_url: Optional[str] = Field(default=UNSET, alias="SignalingUrl")
    """The signaling URL."""

    event_ingestion_url: Optional[str] = Field(default=UNSET, alias="EventIngestionUrl")
    """The event ingestion URL to which you send client meeting events."""


class WebRtcMediaPlacementDict(TypedDict):
    audio_host_url: NotRequired[str]
    audio_fallback_url: NotRequired[str]
    signaling_url: NotRequired[str]
    event_ingestion_url: NotRequired[str]
