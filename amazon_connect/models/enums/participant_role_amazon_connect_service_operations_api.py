from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParticipantRoleAmazonConnectServiceOperationsApi(str, Enum):
    """The role of the participant in the chat conversation. Only CUSTOMER is currently supported. Any other values
    other than CUSTOMER will result in an exception (4xx error)."""

    AGENT = "AGENT"
    CUSTOMER = "CUSTOMER"
    SYSTEM = "SYSTEM"
    CUSTOM_BOT = "CUSTOM_BOT"
    SUPERVISOR = "SUPERVISOR"

    __str__ = str.__str__


ParticipantRoleAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    ParticipantRoleAmazonConnectServiceOperationsApi | str,
    open_enum_validator(ParticipantRoleAmazonConnectServiceOperationsApi),
]
