from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InitiationMethodSearchCriteria(str, Enum):
    INBOUND = "INBOUND"
    OUTBOUND = "OUTBOUND"
    TRANSFER = "TRANSFER"
    QUEUE_TRANSFER = "QUEUE_TRANSFER"
    CALLBACK = "CALLBACK"
    API = "API"
    DISCONNECT = "DISCONNECT"
    MONITOR = "MONITOR"
    EXTERNAL_OUTBOUND = "EXTERNAL_OUTBOUND"
    WEBRTC_API = "WEBRTC_API"
    AGENT_REPLY = "AGENT_REPLY"
    FLOW = "FLOW"

    __str__ = str.__str__


InitiationMethodSearchCriteriaOrStr: TypeAlias = Annotated[
    InitiationMethodSearchCriteria | str, open_enum_validator(InitiationMethodSearchCriteria)
]
