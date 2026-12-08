from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InitiationMethodContactCreateContactRequest(str, Enum):
    """Indicates how the contact was initiated. CreateContact only supports the following initiation methods. Valid
    values by channel are: For VOICE: TRANSFER and the subtype connect:ExternalAudio For EMAIL: OUTBOUND | AGENT_REPLY |
    FLOW For TASK: API The other channels listed below are incorrect. We're working to correct this information."""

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


InitiationMethodContactCreateContactRequestOrStr: TypeAlias = Annotated[
    InitiationMethodContactCreateContactRequest | str, open_enum_validator(InitiationMethodContactCreateContactRequest)
]
