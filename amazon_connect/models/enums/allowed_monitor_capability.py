from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowedMonitorCapability(str, Enum):
    SILENT_MONITOR = "SILENT_MONITOR"
    BARGE = "BARGE"

    __str__ = str.__str__


AllowedMonitorCapabilityOrStr: TypeAlias = Annotated[
    AllowedMonitorCapability | str, open_enum_validator(AllowedMonitorCapability)
]
