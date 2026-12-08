from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Visibility(str, Enum):
    """The visibility setting of the workspace."""

    ALL = "ALL"
    ASSIGNED = "ASSIGNED"
    NONE = "NONE"

    __str__ = str.__str__


VisibilityOrStr: TypeAlias = Annotated[Visibility | str, open_enum_validator(Visibility)]
