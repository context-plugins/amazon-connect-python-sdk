from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAgentStatusSummary(str, Enum):
    """The type of the agent status."""

    ROUTABLE = "ROUTABLE"
    CUSTOM = "CUSTOM"
    OFFLINE = "OFFLINE"

    __str__ = str.__str__


TypeAgentStatusSummaryOrStr: TypeAlias = Annotated[
    TypeAgentStatusSummary | str, open_enum_validator(TypeAgentStatusSummary)
]
