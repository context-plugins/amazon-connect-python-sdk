from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeChatEvent(str, Enum):
    """Type of chat integration event."""

    DISCONNECT = "DISCONNECT"
    MESSAGE = "MESSAGE"
    EVENT = "EVENT"

    __str__ = str.__str__


TypeChatEventOrStr: TypeAlias = Annotated[TypeChatEvent | str, open_enum_validator(TypeChatEvent)]
