from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchTypeSearchableContactAttributes(str, Enum):
    """The match type combining search criteria using multiple searchable contact attributes."""

    MATCH_ALL = "MATCH_ALL"
    MATCH_ANY = "MATCH_ANY"
    MATCH_EXACT = "MATCH_EXACT"
    MATCH_NONE = "MATCH_NONE"

    __str__ = str.__str__


MatchTypeSearchableContactAttributesOrStr: TypeAlias = Annotated[
    MatchTypeSearchableContactAttributes | str, open_enum_validator(MatchTypeSearchableContactAttributes)
]
