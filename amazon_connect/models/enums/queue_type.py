from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueueType(str, Enum):
    """The type of queue."""

    STANDARD = "STANDARD"
    AGENT = "AGENT"

    __str__ = str.__str__


QueueTypeOrStr: TypeAlias = Annotated[QueueType | str, open_enum_validator(QueueType)]
