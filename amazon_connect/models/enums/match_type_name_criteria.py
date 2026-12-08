from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchTypeNameCriteria(str, Enum):
    """The match type combining name search criteria using multiple search texts in a name criteria."""

    MATCH_ALL = "MATCH_ALL"
    MATCH_ANY = "MATCH_ANY"
    MATCH_EXACT = "MATCH_EXACT"
    MATCH_NONE = "MATCH_NONE"

    __str__ = str.__str__


MatchTypeNameCriteriaOrStr: TypeAlias = Annotated[
    MatchTypeNameCriteria | str, open_enum_validator(MatchTypeNameCriteria)
]
