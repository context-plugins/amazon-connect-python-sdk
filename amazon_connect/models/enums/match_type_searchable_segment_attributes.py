from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchTypeSearchableSegmentAttributes(str, Enum):
    """The match type combining search criteria using multiple searchable segment attributes."""

    MATCH_ALL = "MATCH_ALL"
    MATCH_ANY = "MATCH_ANY"
    MATCH_EXACT = "MATCH_EXACT"
    MATCH_NONE = "MATCH_NONE"

    __str__ = str.__str__


MatchTypeSearchableSegmentAttributesOrStr: TypeAlias = Annotated[
    MatchTypeSearchableSegmentAttributes | str, open_enum_validator(MatchTypeSearchableSegmentAttributes)
]
