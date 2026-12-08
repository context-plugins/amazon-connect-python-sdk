from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateContactFlow(str, Enum):
    """The type of flow."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


StateContactFlowOrStr: TypeAlias = Annotated[StateContactFlow | str, open_enum_validator(StateContactFlow)]
