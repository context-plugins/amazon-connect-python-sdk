from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowedUserAction(str, Enum):
    CALL = "CALL"
    DISCARD = "DISCARD"

    __str__ = str.__str__


AllowedUserActionOrStr: TypeAlias = Annotated[AllowedUserAction | str, open_enum_validator(AllowedUserAction)]
