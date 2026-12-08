from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InitiateAs(str, Enum):
    """Initial state of the contact when it's created. Only TASK channel contacts can be initiated with COMPLETED
    state."""

    CONNECTED_TO_USER = "CONNECTED_TO_USER"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


InitiateAsOrStr: TypeAlias = Annotated[InitiateAs | str, open_enum_validator(InitiateAs)]
