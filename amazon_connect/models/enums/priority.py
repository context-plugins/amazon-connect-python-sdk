from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Priority(str, Enum):
    """The priority level of the notification. Valid values are URGENT, HIGH, and LOW."""

    URGENT = "URGENT"
    HIGH = "HIGH"
    LOW = "LOW"

    __str__ = str.__str__


PriorityOrStr: TypeAlias = Annotated[Priority | str, open_enum_validator(Priority)]
