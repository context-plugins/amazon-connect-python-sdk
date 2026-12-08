from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Default(str, Enum):
    """The default font family to use in the workspace theme."""

    ARIAL = "Arial"
    COURIER_NEW = "Courier New"
    GEORGIA = "Georgia"
    TIMES_NEW_ROMAN = "Times New Roman"
    TREBUCHET = "Trebuchet"
    VERDANA = "Verdana"

    __str__ = str.__str__


DefaultOrStr: TypeAlias = Annotated[Default | str, open_enum_validator(Default)]
