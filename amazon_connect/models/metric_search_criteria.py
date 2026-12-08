from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .boolean_condition import BooleanCondition, BooleanConditionDict
from .string_condition import StringCondition, StringConditionDict


class MetricSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[MetricSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions to be met, where at least one condition must be satisfied."""

    and_conditions: Optional[list[MetricSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions that must all be satisfied."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")
    boolean_condition: Optional[BooleanCondition] = Field(default=UNSET, alias="BooleanCondition")


class MetricSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[MetricSearchCriteriaDict]]
    and_conditions: NotRequired[list[MetricSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
    boolean_condition: NotRequired[BooleanConditionDict]
