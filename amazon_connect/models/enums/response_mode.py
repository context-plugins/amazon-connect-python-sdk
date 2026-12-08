from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResponseMode(str, Enum):
    """The mode in which responses should be sent to the participant."""

    INCREMENTAL = "INCREMENTAL"
    COMPLETE = "COMPLETE"

    __str__ = str.__str__


ResponseModeOrStr: TypeAlias = Annotated[ResponseMode | str, open_enum_validator(ResponseMode)]
