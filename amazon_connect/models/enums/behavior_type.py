from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BehaviorType(str, Enum):
    """Specifies the other channels that can be routed to an agent handling their current channel."""

    ROUTE_CURRENT_CHANNEL_ONLY = "ROUTE_CURRENT_CHANNEL_ONLY"
    ROUTE_ANY_CHANNEL = "ROUTE_ANY_CHANNEL"

    __str__ = str.__str__


BehaviorTypeOrStr: TypeAlias = Annotated[BehaviorType | str, open_enum_validator(BehaviorType)]
