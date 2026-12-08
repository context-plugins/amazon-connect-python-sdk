from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionMode(str, Enum):
    """The mode for data import/export execution."""

    ON_DEMAND = "ON_DEMAND"
    SCHEDULED = "SCHEDULED"

    __str__ = str.__str__


ExecutionModeOrStr: TypeAlias = Annotated[ExecutionMode | str, open_enum_validator(ExecutionMode)]
