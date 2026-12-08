from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MatchingRule(SdkBaseModel):
    rule: list[str] = Field(alias="Rule")
    """A single rule level of the MatchRules. Configures how the rule-based matching process should match profiles."""


class MatchingRuleDict(TypedDict):
    rule: list[str]
