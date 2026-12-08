from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactState(str, Enum):
    INCOMING = "INCOMING"
    PENDING = "PENDING"
    CONNECTING = "CONNECTING"
    CONNECTED = "CONNECTED"
    CONNECTED_ONHOLD = "CONNECTED_ONHOLD"
    MISSED = "MISSED"
    ERROR = "ERROR"
    ENDED = "ENDED"
    REJECTED = "REJECTED"

    __str__ = str.__str__


ContactStateOrStr: TypeAlias = Annotated[ContactState | str, open_enum_validator(ContactState)]
