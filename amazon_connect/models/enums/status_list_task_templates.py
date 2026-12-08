from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListTaskTemplates(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusListTaskTemplatesOrStr: TypeAlias = Annotated[
    StatusListTaskTemplates | str, open_enum_validator(StatusListTaskTemplates)
]
