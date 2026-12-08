from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactInteractionType(str, Enum):
    """The contact interaction type for this evaluation form."""

    AGENT = "AGENT"
    AUTOMATED = "AUTOMATED"
    CUSTOMER = "CUSTOMER"

    __str__ = str.__str__


ContactInteractionTypeOrStr: TypeAlias = Annotated[
    ContactInteractionType | str, open_enum_validator(ContactInteractionType)
]
