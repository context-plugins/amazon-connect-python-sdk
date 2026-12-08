from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessType(str, Enum):
    """The value's access type."""

    ALLOW = "ALLOW"

    __str__ = str.__str__


AccessTypeOrStr: TypeAlias = Annotated[AccessType | str, open_enum_validator(AccessType)]
