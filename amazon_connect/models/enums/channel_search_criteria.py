from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelSearchCriteria(str, Enum):
    VOICE = "VOICE"
    CHAT = "CHAT"
    TASK = "TASK"
    EMAIL = "EMAIL"

    __str__ = str.__str__


ChannelSearchCriteriaOrStr: TypeAlias = Annotated[
    ChannelSearchCriteria | str, open_enum_validator(ChannelSearchCriteria)
]
