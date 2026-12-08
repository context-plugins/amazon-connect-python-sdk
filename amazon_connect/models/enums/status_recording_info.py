from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRecordingInfo(str, Enum):
    """The status of the recording/transcript."""

    AVAILABLE = "AVAILABLE"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusRecordingInfoOrStr: TypeAlias = Annotated[StatusRecordingInfo | str, open_enum_validator(StatusRecordingInfo)]
