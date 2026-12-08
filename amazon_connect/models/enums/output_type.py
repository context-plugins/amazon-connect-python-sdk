from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputType(str, Enum):
    """The Contact Lens output type to be returned."""

    RAW = "Raw"
    REDACTED = "Redacted"

    __str__ = str.__str__


OutputTypeOrStr: TypeAlias = Annotated[OutputType | str, open_enum_validator(OutputType)]
