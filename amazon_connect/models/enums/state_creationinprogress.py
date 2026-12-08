from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateCreationinprogress(str, Enum):
    """The current state of the custom vocabulary."""

    CREATION_IN_PROGRESS = "CREATION_IN_PROGRESS"
    ACTIVE = "ACTIVE"
    CREATION_FAILED = "CREATION_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"

    __str__ = str.__str__


StateCreationinprogressOrStr: TypeAlias = Annotated[
    StateCreationinprogress | str, open_enum_validator(StateCreationinprogress)
]
