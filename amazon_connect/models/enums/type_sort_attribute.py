from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSortAttribute(str, Enum):
    """The type of attribute (e.g., profile, calculated)."""

    PROFILE = "PROFILE"
    CALCULATED = "CALCULATED"

    __str__ = str.__str__


TypeSortAttributeOrStr: TypeAlias = Annotated[TypeSortAttribute | str, open_enum_validator(TypeSortAttribute)]
