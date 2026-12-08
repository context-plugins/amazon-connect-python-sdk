from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactRecordingType(str, Enum):
    """The type of recording being operated on."""

    AGENT = "AGENT"
    IVR = "IVR"
    SCREEN = "SCREEN"

    __str__ = str.__str__


ContactRecordingTypeOrStr: TypeAlias = Annotated[ContactRecordingType | str, open_enum_validator(ContactRecordingType)]
