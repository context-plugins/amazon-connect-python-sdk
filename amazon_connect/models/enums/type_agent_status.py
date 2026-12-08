from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAgentStatus(str, Enum):
    """The type of agent status."""

    ROUTABLE = "ROUTABLE"
    CUSTOM = "CUSTOM"
    OFFLINE = "OFFLINE"

    __str__ = str.__str__


TypeAgentStatusOrStr: TypeAlias = Annotated[TypeAgentStatus | str, open_enum_validator(TypeAgentStatus)]
