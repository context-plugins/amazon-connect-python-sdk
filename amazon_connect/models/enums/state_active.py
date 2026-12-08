from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateActive(str, Enum):
    """The type of flow module."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


StateActiveOrStr: TypeAlias = Annotated[StateActive | str, open_enum_validator(StateActive)]
