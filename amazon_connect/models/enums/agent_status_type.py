from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentStatusType(str, Enum):
    ROUTABLE = "ROUTABLE"
    CUSTOM = "CUSTOM"
    OFFLINE = "OFFLINE"

    __str__ = str.__str__


AgentStatusTypeOrStr: TypeAlias = Annotated[AgentStatusType | str, open_enum_validator(AgentStatusType)]
