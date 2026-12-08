from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrafficType(str, Enum):
    """Denotes the class of traffic. Calls with different traffic types are handled differently by Connect Customer. The
    default value is GENERAL. Use CAMPAIGN if EnableAnswerMachineDetection is set to true. For all other cases, use
    GENERAL."""

    GENERAL = "GENERAL"
    CAMPAIGN = "CAMPAIGN"

    __str__ = str.__str__


TrafficTypeOrStr: TypeAlias = Annotated[TrafficType | str, open_enum_validator(TrafficType)]
