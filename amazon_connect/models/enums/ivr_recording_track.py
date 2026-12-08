from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IvrRecordingTrack(str, Enum):
    """Identifies which IVR track is being recorded. One and only one of the track configurations should be presented in
    the request."""

    ALL = "ALL"

    __str__ = str.__str__


IvrRecordingTrackOrStr: TypeAlias = Annotated[IvrRecordingTrack | str, open_enum_validator(IvrRecordingTrack)]
