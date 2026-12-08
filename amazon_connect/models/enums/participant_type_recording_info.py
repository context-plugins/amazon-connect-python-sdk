from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParticipantTypeRecordingInfo(str, Enum):
    """Information about the conversation participant, whether they are an agent or contact. The participant types are
    as follows: All Manager Agent Customer Thirdparty Supervisor"""

    ALL = "ALL"
    MANAGER = "MANAGER"
    AGENT = "AGENT"
    CUSTOMER = "CUSTOMER"
    THIRDPARTY = "THIRDPARTY"

    __str__ = str.__str__


ParticipantTypeRecordingInfoOrStr: TypeAlias = Annotated[
    ParticipantTypeRecordingInfo | str, open_enum_validator(ParticipantTypeRecordingInfo)
]
