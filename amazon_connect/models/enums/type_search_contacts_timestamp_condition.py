from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSearchContactsTimestampCondition(str, Enum):
    """Type of the timestamps to use for the filter."""

    INITIATION_TIMESTAMP = "INITIATION_TIMESTAMP"
    SCHEDULED_TIMESTAMP = "SCHEDULED_TIMESTAMP"
    CONNECTED_TO_AGENT_TIMESTAMP = "CONNECTED_TO_AGENT_TIMESTAMP"
    DISCONNECT_TIMESTAMP = "DISCONNECT_TIMESTAMP"
    ENQUEUE_TIMESTAMP = "ENQUEUE_TIMESTAMP"

    __str__ = str.__str__


TypeSearchContactsTimestampConditionOrStr: TypeAlias = Annotated[
    TypeSearchContactsTimestampCondition | str, open_enum_validator(TypeSearchContactsTimestampCondition)
]
