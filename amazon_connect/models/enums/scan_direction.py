from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanDirection(str, Enum):
    """The direction from StartPosition from which to retrieve message. Default: BACKWARD when no StartPosition is
    provided, FORWARD with StartPosition."""

    FORWARD = "FORWARD"
    BACKWARD = "BACKWARD"

    __str__ = str.__str__


ScanDirectionOrStr: TypeAlias = Annotated[ScanDirection | str, open_enum_validator(ScanDirection)]
