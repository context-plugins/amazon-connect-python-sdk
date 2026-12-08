from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QuickConnectTypeListQuickConnects(str, Enum):
    USER = "USER"
    QUEUE = "QUEUE"
    PHONE_NUMBER = "PHONE_NUMBER"
    FLOW = "FLOW"

    __str__ = str.__str__


QuickConnectTypeListQuickConnectsOrStr: TypeAlias = Annotated[
    QuickConnectTypeListQuickConnects | str, open_enum_validator(QuickConnectTypeListQuickConnects)
]
