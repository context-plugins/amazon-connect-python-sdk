from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageProcessingStatus(str, Enum):
    """The status of Message Processing for the message."""

    PROCESSING = "PROCESSING"
    FAILED = "FAILED"
    REJECTED = "REJECTED"

    __str__ = str.__str__


MessageProcessingStatusOrStr: TypeAlias = Annotated[
    MessageProcessingStatus | str, open_enum_validator(MessageProcessingStatus)
]
