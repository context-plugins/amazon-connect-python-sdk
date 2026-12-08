from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParticipantRoleSystem(str, Enum):
    """The role of the participant. For example, is it a customer, agent, or system."""

    AGENT = "AGENT"
    CUSTOMER = "CUSTOMER"
    SYSTEM = "SYSTEM"
    CUSTOM_BOT = "CUSTOM_BOT"
    SUPERVISOR = "SUPERVISOR"

    __str__ = str.__str__


ParticipantRoleSystemOrStr: TypeAlias = Annotated[
    ParticipantRoleSystem | str, open_enum_validator(ParticipantRoleSystem)
]
