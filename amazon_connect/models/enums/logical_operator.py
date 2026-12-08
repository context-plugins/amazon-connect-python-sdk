from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogicalOperator(str, Enum):
    """The operator used to combine multiple dimensions."""

    ANY = "ANY"
    ALL = "ALL"
    NONE = "NONE"

    __str__ = str.__str__


LogicalOperatorOrStr: TypeAlias = Annotated[LogicalOperator | str, open_enum_validator(LogicalOperator)]
