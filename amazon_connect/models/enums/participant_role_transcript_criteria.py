from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParticipantRoleTranscriptCriteria(str, Enum):
    """The participant role in a transcript"""

    AGENT = "AGENT"
    CUSTOMER = "CUSTOMER"
    SYSTEM = "SYSTEM"
    CUSTOM_BOT = "CUSTOM_BOT"
    SUPERVISOR = "SUPERVISOR"

    __str__ = str.__str__


ParticipantRoleTranscriptCriteriaOrStr: TypeAlias = Annotated[
    ParticipantRoleTranscriptCriteria | str, open_enum_validator(ParticipantRoleTranscriptCriteria)
]
