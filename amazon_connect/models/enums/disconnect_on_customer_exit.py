from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DisconnectOnCustomerExit(str, Enum):
    AGENT = "AGENT"

    __str__ = str.__str__


DisconnectOnCustomerExitOrStr: TypeAlias = Annotated[
    DisconnectOnCustomerExit | str, open_enum_validator(DisconnectOnCustomerExit)
]
