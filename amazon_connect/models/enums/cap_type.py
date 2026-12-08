from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapType(str, Enum):
    """The type of diversity cap to apply. Valid values are PERCENTAGE (interpret Target as a percentage of returned
    items) and VALUE (interpret Target as an absolute count)."""

    PERCENTAGE = "PERCENTAGE"
    VALUE = "VALUE"

    __str__ = str.__str__


CapTypeOrStr: TypeAlias = Annotated[CapType | str, open_enum_validator(CapType)]
