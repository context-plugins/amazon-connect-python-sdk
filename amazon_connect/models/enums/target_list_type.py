from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetListType(str, Enum):
    """The type of target list that will be used to filter the users."""

    PROFICIENCIES = "PROFICIENCIES"

    __str__ = str.__str__


TargetListTypeOrStr: TypeAlias = Annotated[TargetListType | str, open_enum_validator(TargetListType)]
