from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Grouping(str, Enum):
    QUEUE = "QUEUE"
    CHANNEL = "CHANNEL"
    ROUTING_PROFILE = "ROUTING_PROFILE"
    ROUTING_STEP_EXPRESSION = "ROUTING_STEP_EXPRESSION"
    AGENT_STATUS = "AGENT_STATUS"
    SUBTYPE = "SUBTYPE"
    VALIDATION_TEST_TYPE = "VALIDATION_TEST_TYPE"

    __str__ = str.__str__


GroupingOrStr: TypeAlias = Annotated[Grouping | str, open_enum_validator(Grouping)]
