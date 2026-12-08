from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Include(str, Enum):
    """Define whether to include or exclude objects for Calculated Attributed calculation that fit the filter groups
    criteria."""

    ALL = "ALL"
    ANY = "ANY"
    NONE = "NONE"

    __str__ = str.__str__


IncludeOrStr: TypeAlias = Annotated[Include | str, open_enum_validator(Include)]
