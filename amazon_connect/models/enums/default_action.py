from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultAction(str, Enum):
    """An enablement action that if condition is not satisfied."""

    DISABLE = "DISABLE"
    ENABLE = "ENABLE"

    __str__ = str.__str__


DefaultActionOrStr: TypeAlias = Annotated[DefaultAction | str, open_enum_validator(DefaultAction)]
