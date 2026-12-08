from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParticipantRoleAmazonConnectServiceParticipantApi(str, Enum):
    """The role of the sender. For example, is it a customer, agent, or system."""

    AGENT = "AGENT"
    CUSTOMER = "CUSTOMER"
    SYSTEM = "SYSTEM"
    CUSTOM_BOT = "CUSTOM_BOT"
    SUPERVISOR = "SUPERVISOR"

    __str__ = str.__str__


ParticipantRoleAmazonConnectServiceParticipantApiOrStr: TypeAlias = Annotated[
    ParticipantRoleAmazonConnectServiceParticipantApi | str,
    open_enum_validator(ParticipantRoleAmazonConnectServiceParticipantApi),
]
