from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityTypeUser(str, Enum):
    """Only supported type is AI_AGENT."""

    USER = "USER"
    AI_AGENT = "AI_AGENT"

    __str__ = str.__str__


EntityTypeUserOrStr: TypeAlias = Annotated[EntityTypeUser | str, open_enum_validator(EntityTypeUser)]
