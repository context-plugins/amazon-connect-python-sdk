from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LexVersion(str, Enum):
    V1 = "V1"
    V2 = "V2"

    __str__ = str.__str__


LexVersionOrStr: TypeAlias = Annotated[LexVersion | str, open_enum_validator(LexVersion)]
