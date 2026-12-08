from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meeting_features_configuration import MeetingFeaturesConfiguration, MeetingFeaturesConfigurationDict
from .web_rtc_media_placement import WebRtcMediaPlacement, WebRtcMediaPlacementDict


class WebRtcMeeting(SdkBaseModel):
    media_placement: Optional[WebRtcMediaPlacement] = Field(default=UNSET, alias="MediaPlacement")
    meeting_features: Optional[MeetingFeaturesConfiguration] = Field(default=UNSET, alias="MeetingFeatures")
    meeting_id: Optional[str] = Field(default=UNSET, alias="MeetingId")
    """The Amazon Chime SDK meeting ID."""


class WebRtcMeetingDict(TypedDict):
    media_placement: NotRequired[WebRtcMediaPlacementDict]
    meeting_features: NotRequired[MeetingFeaturesConfigurationDict]
    meeting_id: NotRequired[str]
