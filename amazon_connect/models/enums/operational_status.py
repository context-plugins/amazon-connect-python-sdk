from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationalStatus(str, Enum):
    """Indicates whether the status is open or closed during the override period. This status determines how the
    override modifies the base hours of operation schedule."""

    OPEN = "OPEN"
    CLOSED = "CLOSED"

    __str__ = str.__str__


OperationalStatusOrStr: TypeAlias = Annotated[OperationalStatus | str, open_enum_validator(OperationalStatus)]
