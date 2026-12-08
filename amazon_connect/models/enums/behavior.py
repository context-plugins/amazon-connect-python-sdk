from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Behavior(str, Enum):
    """Controls whether redaction is applied to the analytics output. Valid values: Enable | Disable."""

    ENABLE = "Enable"
    DISABLE = "Disable"

    __str__ = str.__str__


BehaviorOrStr: TypeAlias = Annotated[Behavior | str, open_enum_validator(Behavior)]
