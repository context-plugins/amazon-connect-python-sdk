from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.media_stream_type import MediaStreamTypeOrStr
from .enums.participant_type_recording_info import ParticipantTypeRecordingInfoOrStr
from .enums.status_recording_info import StatusRecordingInfoOrStr
from .enums.storage_type import StorageTypeOrStr


class RecordingInfo(SdkBaseModel):
    storage_type: Optional[StorageTypeOrStr] = Field(default=UNSET, alias="StorageType")
    """Where the recording/transcript is stored."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The location, in Amazon S3, for the recording/transcript."""

    media_stream_type: Optional[MediaStreamTypeOrStr] = Field(default=UNSET, alias="MediaStreamType")
    """Information about the media stream used during the conversation."""

    participant_type: Optional[ParticipantTypeRecordingInfoOrStr] = Field(default=UNSET, alias="ParticipantType")
    """Information about the conversation participant, whether they are an agent or contact. The participant types are
    as follows: All Manager Agent Customer Thirdparty Supervisor"""

    fragment_start_number: Optional[str] = Field(default=UNSET, alias="FragmentStartNumber")
    """The number that identifies the Kinesis Video Streams fragment where the customer audio stream started."""

    fragment_stop_number: Optional[str] = Field(default=UNSET, alias="FragmentStopNumber")
    """The number that identifies the Kinesis Video Streams fragment where the customer audio stream stopped."""

    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTimestamp")
    """When the conversation of the last leg of the recording started in UTC time."""

    stop_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StopTimestamp")
    """When the conversation of the last leg of recording stopped in UTC time."""

    status: Optional[StatusRecordingInfoOrStr] = Field(default=UNSET, alias="Status")
    """The status of the recording/transcript."""

    deletion_reason: Optional[str] = Field(default=UNSET, alias="DeletionReason")
    """If the recording/transcript was deleted, this is the reason entered for the deletion."""

    unprocessed_transcript_location: Optional[str] = Field(default=UNSET, alias="UnprocessedTranscriptLocation")
    """The location, in Amazon S3, for the unprocessed transcript if any media processing was performed."""


class RecordingInfoDict(TypedDict):
    storage_type: NotRequired[StorageTypeOrStr]
    location: NotRequired[str]
    media_stream_type: NotRequired[MediaStreamTypeOrStr]
    participant_type: NotRequired[ParticipantTypeRecordingInfoOrStr]
    fragment_start_number: NotRequired[str]
    fragment_stop_number: NotRequired[str]
    start_timestamp: NotRequired[RFC3339DateTime]
    stop_timestamp: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusRecordingInfoOrStr]
    deletion_reason: NotRequired[str]
    unprocessed_transcript_location: NotRequired[str]
