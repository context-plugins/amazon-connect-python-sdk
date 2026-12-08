from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryResult(str, Enum):
    """Describes whether the profile was absent or present in the segment."""

    PRESENT = "PRESENT"
    ABSENT = "ABSENT"

    __str__ = str.__str__


QueryResultOrStr: TypeAlias = Annotated[QueryResult | str, open_enum_validator(QueryResult)]
