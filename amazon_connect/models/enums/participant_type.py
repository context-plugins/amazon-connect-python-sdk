from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParticipantType(str, Enum):
    """Information about the conversation participant. Following are the participant types: [Agent, Customer,
    Supervisor]."""

    ALL = "ALL"
    MANAGER = "MANAGER"
    AGENT = "AGENT"
    CUSTOMER = "CUSTOMER"
    THIRDPARTY = "THIRDPARTY"

    __str__ = str.__str__


ParticipantTypeOrStr: TypeAlias = Annotated[ParticipantType | str, open_enum_validator(ParticipantType)]
