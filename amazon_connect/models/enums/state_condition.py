from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateCondition(str, Enum):
    """The state of the flow."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


StateConditionOrStr: TypeAlias = Annotated[StateCondition | str, open_enum_validator(StateCondition)]
