from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchType(str, Enum):
    """The match type combining search criteria using multiple search texts in a transcript criteria."""

    MATCH_ALL = "MATCH_ALL"
    MATCH_ANY = "MATCH_ANY"
    MATCH_EXACT = "MATCH_EXACT"
    MATCH_NONE = "MATCH_NONE"

    __str__ = str.__str__


MatchTypeOrStr: TypeAlias = Annotated[MatchType | str, open_enum_validator(MatchType)]
