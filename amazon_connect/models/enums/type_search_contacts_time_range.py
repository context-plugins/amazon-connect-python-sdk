from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSearchContactsTimeRange(str, Enum):
    """The type of timestamp to search."""

    INITIATION_TIMESTAMP = "INITIATION_TIMESTAMP"
    SCHEDULED_TIMESTAMP = "SCHEDULED_TIMESTAMP"
    CONNECTED_TO_AGENT_TIMESTAMP = "CONNECTED_TO_AGENT_TIMESTAMP"
    DISCONNECT_TIMESTAMP = "DISCONNECT_TIMESTAMP"
    ENQUEUE_TIMESTAMP = "ENQUEUE_TIMESTAMP"

    __str__ = str.__str__


TypeSearchContactsTimeRangeOrStr: TypeAlias = Annotated[
    TypeSearchContactsTimeRange | str, open_enum_validator(TypeSearchContactsTimeRange)
]
