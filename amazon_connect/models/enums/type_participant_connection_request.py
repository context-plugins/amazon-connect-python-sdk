from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeParticipantConnectionRequest(str, Enum):
    WEBSOCKET = "WEBSOCKET"
    CONNECTION_CREDENTIALS = "CONNECTION_CREDENTIALS"
    WEBRTC_CONNECTION = "WEBRTC_CONNECTION"

    __str__ = str.__str__


TypeParticipantConnectionRequestOrStr: TypeAlias = Annotated[
    TypeParticipantConnectionRequest | str, open_enum_validator(TypeParticipantConnectionRequest)
]
