from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEnabled(str, Enum):
    """The status of the queue."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusEnabledOrStr: TypeAlias = Annotated[StatusEnabled | str, open_enum_validator(StatusEnabled)]
