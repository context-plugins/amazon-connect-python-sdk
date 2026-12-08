from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QuickConnectType(str, Enum):
    """The type of quick connect. In the Connect Customer admin website, when you create a quick connect, you are
    prompted to assign one of the following types: Agent (USER), External (PHONE_NUMBER), or Queue (QUEUE)."""

    USER = "USER"
    QUEUE = "QUEUE"
    PHONE_NUMBER = "PHONE_NUMBER"
    FLOW = "FLOW"

    __str__ = str.__str__


QuickConnectTypeOrStr: TypeAlias = Annotated[QuickConnectType | str, open_enum_validator(QuickConnectType)]
