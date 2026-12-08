from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .media_placement import MediaPlacement, MediaPlacementDict
from .meeting_features_configuration import MeetingFeaturesConfiguration, MeetingFeaturesConfigurationDict


class Meeting(SdkBaseModel):
    media_region: Optional[str] = Field(default=UNSET, alias="MediaRegion")
    """The Amazon Web Services Region in which you create the meeting."""

    media_placement: Optional[MediaPlacement] = Field(default=UNSET, alias="MediaPlacement")
    meeting_features: Optional[MeetingFeaturesConfiguration] = Field(default=UNSET, alias="MeetingFeatures")
    meeting_id: Optional[str] = Field(default=UNSET, alias="MeetingId")
    """The Amazon Chime SDK meeting ID."""


class MeetingDict(TypedDict):
    media_region: NotRequired[str]
    media_placement: NotRequired[MediaPlacementDict]
    meeting_features: NotRequired[MeetingFeaturesConfigurationDict]
    meeting_id: NotRequired[str]
