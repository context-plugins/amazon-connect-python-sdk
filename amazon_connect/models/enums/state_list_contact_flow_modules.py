from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateListContactFlowModules(str, Enum):
    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


StateListContactFlowModulesOrStr: TypeAlias = Annotated[
    StateListContactFlowModules | str, open_enum_validator(StateListContactFlowModules)
]
