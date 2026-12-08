from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_features import AudioFeatures, AudioFeaturesDict


class MeetingFeaturesConfiguration(SdkBaseModel):
    audio: Optional[AudioFeatures] = Field(default=UNSET, alias="Audio")


class MeetingFeaturesConfigurationDict(TypedDict):
    audio: NotRequired[AudioFeaturesDict]
