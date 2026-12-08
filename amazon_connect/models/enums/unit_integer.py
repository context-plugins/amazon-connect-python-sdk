from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitInteger(str, Enum):
    """The display unit for the metric's data."""

    INTEGER = "INTEGER"
    DOUBLE = "DOUBLE"
    PERCENT = "PERCENT"
    SECONDS = "SECONDS"

    __str__ = str.__str__


UnitIntegerOrStr: TypeAlias = Annotated[UnitInteger | str, open_enum_validator(UnitInteger)]
