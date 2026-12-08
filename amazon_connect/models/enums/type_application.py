from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeApplication(str, Enum):
    """Type of Application."""

    MCP = "MCP"
    THIRD_PARTY_APPLICATION = "THIRD_PARTY_APPLICATION"

    __str__ = str.__str__


TypeApplicationOrStr: TypeAlias = Annotated[TypeApplication | str, open_enum_validator(TypeApplication)]
