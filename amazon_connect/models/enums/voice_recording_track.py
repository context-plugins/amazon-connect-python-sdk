from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VoiceRecordingTrack(str, Enum):
    """Identifies which track is being recorded."""

    FROM_AGENT = "FROM_AGENT"
    TO_AGENT = "TO_AGENT"
    ALL = "ALL"

    __str__ = str.__str__


VoiceRecordingTrackOrStr: TypeAlias = Annotated[VoiceRecordingTrack | str, open_enum_validator(VoiceRecordingTrack)]
