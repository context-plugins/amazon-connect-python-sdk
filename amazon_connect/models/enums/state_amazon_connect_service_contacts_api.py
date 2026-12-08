from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonConnectServiceContactsApi(str, Enum):
    """The state of the transition."""

    INITIAL = "INITIAL"
    CONNECTED = "CONNECTED"
    DISCONNECTED = "DISCONNECTED"
    MISSED = "MISSED"

    __str__ = str.__str__


StateAmazonConnectServiceContactsApiOrStr: TypeAlias = Annotated[
    StateAmazonConnectServiceContactsApi | str, open_enum_validator(StateAmazonConnectServiceContactsApi)
]
