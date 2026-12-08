from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Condition(str, Enum):
    """An automation condition for a Contact Lens category."""

    PRESENT = "PRESENT"
    NOT_PRESENT = "NOT_PRESENT"

    __str__ = str.__str__


ConditionOrStr: TypeAlias = Annotated[Condition | str, open_enum_validator(Condition)]
