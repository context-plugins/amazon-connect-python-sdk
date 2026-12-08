from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Name(str, Enum):
    """The name of the metric to retrieve. Supported values are POSITION_IN_QUEUE (returns the contact's current
    position in the queue) and ESTIMATED_WAIT_TIME (returns the predicted wait time in seconds)."""

    ESTIMATED_WAIT_TIME = "ESTIMATED_WAIT_TIME"
    POSITION_IN_QUEUE = "POSITION_IN_QUEUE"

    __str__ = str.__str__


NameOrStr: TypeAlias = Annotated[Name | str, open_enum_validator(Name)]
