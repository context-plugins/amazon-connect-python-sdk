from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStep(str, Enum):
    """Represents status of the Routing step."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    JOINED = "JOINED"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


StatusStepOrStr: TypeAlias = Annotated[StatusStep | str, open_enum_validator(StatusStep)]
