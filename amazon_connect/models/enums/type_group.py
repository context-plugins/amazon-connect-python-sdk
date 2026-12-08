from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGroup(str, Enum):
    """Defines how to interact with the profiles found in the current filtering."""

    ALL = "ALL"
    ANY = "ANY"
    NONE = "NONE"

    __str__ = str.__str__


TypeGroupOrStr: TypeAlias = Annotated[TypeGroup | str, open_enum_validator(TypeGroup)]
