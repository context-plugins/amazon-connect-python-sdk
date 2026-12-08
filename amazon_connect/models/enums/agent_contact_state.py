from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentContactState(str, Enum):
    """The state of the contact. When AgentContactState is set to CONNECTED_ONHOLD, StateStartTimestamp is not changed.
    Instead, StateStartTimestamp reflects the time the contact was CONNECTED to the agent."""

    INCOMING = "INCOMING"
    PENDING = "PENDING"
    CONNECTING = "CONNECTING"
    CONNECTED = "CONNECTED"
    CONNECTED_ONHOLD = "CONNECTED_ONHOLD"
    MISSED = "MISSED"
    ERROR = "ERROR"
    ENDED = "ENDED"
    REJECTED = "REJECTED"

    __str__ = str.__str__


AgentContactStateOrStr: TypeAlias = Annotated[AgentContactState | str, open_enum_validator(AgentContactState)]
