from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureMode(str, Enum):
    """The desired behavior for failed message processing."""

    DELIVER_UNPROCESSED_MESSAGE = "DELIVER_UNPROCESSED_MESSAGE"
    DO_NOT_DELIVER_UNPROCESSED_MESSAGE = "DO_NOT_DELIVER_UNPROCESSED_MESSAGE"

    __str__ = str.__str__


FailureModeOrStr: TypeAlias = Annotated[FailureMode | str, open_enum_validator(FailureMode)]
