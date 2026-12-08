from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PartyType(str, Enum):
    """The type of profile used to describe the customer."""

    INDIVIDUAL = "INDIVIDUAL"
    BUSINESS = "BUSINESS"
    OTHER = "OTHER"

    __str__ = str.__str__


PartyTypeOrStr: TypeAlias = Annotated[PartyType | str, open_enum_validator(PartyType)]
