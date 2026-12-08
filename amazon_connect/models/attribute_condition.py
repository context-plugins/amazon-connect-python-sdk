from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .match_criteria import MatchCriteria, MatchCriteriaDict
from .range import Range, RangeDict


class AttributeCondition(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of predefined attribute."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of predefined attribute."""

    proficiency_level: Optional[float] = Field(default=UNSET, alias="ProficiencyLevel")
    """The proficiency level of the condition."""

    range_: Optional[Range] = Field(default=UNSET, alias="Range")
    match_criteria: Optional[MatchCriteria] = Field(default=UNSET, alias="MatchCriteria")
    comparison_operator: Optional[str] = Field(default=UNSET, alias="ComparisonOperator")
    """The operator of the condition."""


class AttributeConditionDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
    proficiency_level: NotRequired[float]
    range_: NotRequired[RangeDict]
    match_criteria: NotRequired[MatchCriteriaDict]
    comparison_operator: NotRequired[str]
