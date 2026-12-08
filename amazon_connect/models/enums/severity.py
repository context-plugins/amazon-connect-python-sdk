from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Severity(str, Enum):
    """The severity of the finding. Valid values: WARNING, ERROR."""

    WARNING = "WARNING"
    ERROR = "ERROR"

    __str__ = str.__str__


SeverityOrStr: TypeAlias = Annotated[Severity | str, open_enum_validator(Severity)]
