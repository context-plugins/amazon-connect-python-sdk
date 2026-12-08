from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HierarchyGroupMatchType(str, Enum):
    """The type of hierarchy group match."""

    EXACT = "EXACT"
    WITH_CHILD_GROUPS = "WITH_CHILD_GROUPS"

    __str__ = str.__str__


HierarchyGroupMatchTypeOrStr: TypeAlias = Annotated[
    HierarchyGroupMatchType | str, open_enum_validator(HierarchyGroupMatchType)
]
