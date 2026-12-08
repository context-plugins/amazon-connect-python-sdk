from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParticipantRoleParticipantDetailsToAdd(str, Enum):
    """The role of the participant being added."""

    AGENT = "AGENT"
    CUSTOMER = "CUSTOMER"
    SYSTEM = "SYSTEM"
    CUSTOM_BOT = "CUSTOM_BOT"
    SUPERVISOR = "SUPERVISOR"

    __str__ = str.__str__


ParticipantRoleParticipantDetailsToAddOrStr: TypeAlias = Annotated[
    ParticipantRoleParticipantDetailsToAdd | str, open_enum_validator(ParticipantRoleParticipantDetailsToAdd)
]
