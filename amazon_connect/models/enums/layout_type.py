from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LayoutType(str, Enum):
    """The type of layout that can be used to view data under a Customer Profiles domain."""

    PROFILE_EXPLORER = "PROFILE_EXPLORER"

    __str__ = str.__str__


LayoutTypeOrStr: TypeAlias = Annotated[LayoutType | str, open_enum_validator(LayoutType)]
