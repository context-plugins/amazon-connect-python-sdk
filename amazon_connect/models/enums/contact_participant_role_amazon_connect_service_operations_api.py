from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactParticipantRoleAmazonConnectServiceOperationsApi(str, Enum):
    """Role of a contact participant in the evaluation."""

    AGENT = "AGENT"
    SYSTEM = "SYSTEM"
    CUSTOM_BOT = "CUSTOM_BOT"
    CUSTOMER = "CUSTOMER"

    __str__ = str.__str__


ContactParticipantRoleAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    ContactParticipantRoleAmazonConnectServiceOperationsApi | str,
    open_enum_validator(ContactParticipantRoleAmazonConnectServiceOperationsApi),
]
