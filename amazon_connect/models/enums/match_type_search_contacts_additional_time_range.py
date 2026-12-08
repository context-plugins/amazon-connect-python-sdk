from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchTypeSearchContactsAdditionalTimeRange(str, Enum):
    """The match type combining multiple time range filters."""

    MATCH_ALL = "MATCH_ALL"
    MATCH_ANY = "MATCH_ANY"
    MATCH_EXACT = "MATCH_EXACT"
    MATCH_NONE = "MATCH_NONE"

    __str__ = str.__str__


MatchTypeSearchContactsAdditionalTimeRangeOrStr: TypeAlias = Annotated[
    MatchTypeSearchContactsAdditionalTimeRange | str, open_enum_validator(MatchTypeSearchContactsAdditionalTimeRange)
]
