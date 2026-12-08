from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OverrideTypeVariantNpoxky(str, Enum):
    """Whether the override will be defined as a standard or as a recurring event. For more information about how
    override types are applied, see Build your list of overrides in the Administrator Guide."""

    STANDARD = "STANDARD"
    OPEN = "OPEN"
    CLOSED = "CLOSED"

    __str__ = str.__str__


OverrideTypeVariantNpoxkyOrStr: TypeAlias = Annotated[
    OverrideTypeVariantNpoxky | str, open_enum_validator(OverrideTypeVariantNpoxky)
]
