from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueueTypeCondition(str, Enum):
    """The type of queue."""

    STANDARD = "STANDARD"

    __str__ = str.__str__


QueueTypeConditionOrStr: TypeAlias = Annotated[QueueTypeCondition | str, open_enum_validator(QueueTypeCondition)]
