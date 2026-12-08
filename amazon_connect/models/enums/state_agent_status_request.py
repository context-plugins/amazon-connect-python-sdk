from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAgentStatusRequest(str, Enum):
    """The state of the status."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateAgentStatusRequestOrStr: TypeAlias = Annotated[
    StateAgentStatusRequest | str, open_enum_validator(StateAgentStatusRequest)
]
