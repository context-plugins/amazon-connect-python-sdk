from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueueTypeListQueues(str, Enum):
    STANDARD = "STANDARD"
    AGENT = "AGENT"

    __str__ = str.__str__


QueueTypeListQueuesOrStr: TypeAlias = Annotated[QueueTypeListQueues | str, open_enum_validator(QueueTypeListQueues)]
