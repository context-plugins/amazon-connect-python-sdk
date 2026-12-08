from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventType(str, Enum):
    """The type of event that triggered the membership change. The following are valid values: LIVE: Real-time event
    triggered by a profile or calculated attribute change (Classic segments only). SCHEDULE: Event generated during a
    scheduled execution."""

    LIVE = "LIVE"
    SCHEDULE = "SCHEDULE"

    __str__ = str.__str__


EventTypeOrStr: TypeAlias = Annotated[EventType | str, open_enum_validator(EventType)]
