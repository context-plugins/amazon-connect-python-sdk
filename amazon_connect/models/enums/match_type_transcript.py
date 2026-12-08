from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchTypeTranscript(str, Enum):
    """The match type combining search criteria using multiple transcript criteria."""

    MATCH_ALL = "MATCH_ALL"
    MATCH_ANY = "MATCH_ANY"
    MATCH_EXACT = "MATCH_EXACT"
    MATCH_NONE = "MATCH_NONE"

    __str__ = str.__str__


MatchTypeTranscriptOrStr: TypeAlias = Annotated[MatchTypeTranscript | str, open_enum_validator(MatchTypeTranscript)]
