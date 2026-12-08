from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TranscriptType(str, Enum):
    """Transcript type."""

    RAW = "RAW"
    REDACTED = "REDACTED"

    __str__ = str.__str__


TranscriptTypeOrStr: TypeAlias = Annotated[TranscriptType | str, open_enum_validator(TranscriptType)]
