from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .boolean_condition import BooleanCondition, BooleanConditionDict
from .date_time_condition import DateTimeCondition, DateTimeConditionDict
from .number_condition import NumberCondition, NumberConditionDict
from .string_condition import StringCondition, StringConditionDict


class EvaluationFormSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[EvaluationFormSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[EvaluationFormSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions which would be applied together with an AND condition."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")
    number_condition: Optional[NumberCondition] = Field(default=UNSET, alias="NumberCondition")
    boolean_condition: Optional[BooleanCondition] = Field(default=UNSET, alias="BooleanCondition")
    date_time_condition: Optional[DateTimeCondition] = Field(default=UNSET, alias="DateTimeCondition")


class EvaluationFormSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[EvaluationFormSearchCriteriaDict]]
    and_conditions: NotRequired[list[EvaluationFormSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
    number_condition: NotRequired[NumberConditionDict]
    boolean_condition: NotRequired[BooleanConditionDict]
    date_time_condition: NotRequired[DateTimeConditionDict]
