from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactParticipantRole(str, Enum):
    """The role of the contact participant."""

    AGENT = "AGENT"
    SYSTEM = "SYSTEM"
    CUSTOM_BOT = "CUSTOM_BOT"
    CUSTOMER = "CUSTOMER"

    __str__ = str.__str__


ContactParticipantRoleOrStr: TypeAlias = Annotated[
    ContactParticipantRole | str, open_enum_validator(ContactParticipantRole)
]
