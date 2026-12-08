from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EchoReduction(str, Enum):
    """Makes echo reduction available to clients who connect to the meeting."""

    AVAILABLE = "AVAILABLE"
    UNAVAILABLE = "UNAVAILABLE"

    __str__ = str.__str__


EchoReductionOrStr: TypeAlias = Annotated[EchoReduction | str, open_enum_validator(EchoReduction)]
