from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParticipantRole(str, Enum):
    """The role of the participant in the chat conversation."""

    CUSTOMER = "CUSTOMER"
    AGENT = "AGENT"

    __str__ = str.__str__


ParticipantRoleOrStr: TypeAlias = Annotated[ParticipantRole | str, open_enum_validator(ParticipantRole)]
