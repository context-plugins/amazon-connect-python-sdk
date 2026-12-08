from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerType(str, Enum):
    """Specifies the type of flow trigger. It can be OnDemand, Scheduled, or Event."""

    SCHEDULED = "Scheduled"
    EVENT = "Event"
    ON_DEMAND = "OnDemand"

    __str__ = str.__str__


TriggerTypeOrStr: TypeAlias = Annotated[TriggerType | str, open_enum_validator(TriggerType)]
