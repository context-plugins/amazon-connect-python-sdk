from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DisplayAs(str, Enum):
    """The display mode of the single select question."""

    DROPDOWN = "DROPDOWN"
    RADIO = "RADIO"

    __str__ = str.__str__


DisplayAsOrStr: TypeAlias = Annotated[DisplayAs | str, open_enum_validator(DisplayAs)]
