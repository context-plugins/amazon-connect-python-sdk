from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchTypeSearchableAgentCriteriaStep(str, Enum):
    """The match type combining multiple agent criteria steps."""

    MATCH_ALL = "MATCH_ALL"
    MATCH_ANY = "MATCH_ANY"
    MATCH_EXACT = "MATCH_EXACT"
    MATCH_NONE = "MATCH_NONE"

    __str__ = str.__str__


MatchTypeSearchableAgentCriteriaStepOrStr: TypeAlias = Annotated[
    MatchTypeSearchableAgentCriteriaStep | str, open_enum_validator(MatchTypeSearchableAgentCriteriaStep)
]
