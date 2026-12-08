from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ivr_recording_track import IvrRecordingTrackOrStr
from .enums.voice_recording_track import VoiceRecordingTrackOrStr


class VoiceRecordingConfiguration(SdkBaseModel):
    voice_recording_track: Optional[VoiceRecordingTrackOrStr] = Field(default=UNSET, alias="VoiceRecordingTrack")
    """Identifies which track is being recorded."""

    ivr_recording_track: Optional[IvrRecordingTrackOrStr] = Field(default=UNSET, alias="IvrRecordingTrack")
    """Identifies which IVR track is being recorded. One and only one of the track configurations should be presented in
    the request."""


class VoiceRecordingConfigurationDict(TypedDict):
    voice_recording_track: NotRequired[VoiceRecordingTrackOrStr]
    ivr_recording_track: NotRequired[IvrRecordingTrackOrStr]
