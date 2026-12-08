from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeItem(str, Enum):
    """Type of the item: message or event."""

    TYPING = "TYPING"
    PARTICIPANT_JOINED = "PARTICIPANT_JOINED"
    PARTICIPANT_LEFT = "PARTICIPANT_LEFT"
    CHAT_ENDED = "CHAT_ENDED"
    TRANSFER_SUCCEEDED = "TRANSFER_SUCCEEDED"
    TRANSFER_FAILED = "TRANSFER_FAILED"
    MESSAGE = "MESSAGE"
    EVENT = "EVENT"
    ATTACHMENT = "ATTACHMENT"
    CONNECTION_ACK = "CONNECTION_ACK"
    MESSAGE_DELIVERED = "MESSAGE_DELIVERED"
    MESSAGE_READ = "MESSAGE_READ"

    __str__ = str.__str__


TypeItemOrStr: TypeAlias = Annotated[TypeItem | str, open_enum_validator(TypeItem)]
