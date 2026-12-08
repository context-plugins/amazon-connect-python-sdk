from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelFilters(str, Enum):
    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelFiltersOrStr: TypeAlias = Annotated[ChannelFilters | str, open_enum_validator(ChannelFilters)]
