from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_condition import StringCondition, StringConditionDict


class HoursOfOperationSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[HoursOfOperationSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[HoursOfOperationSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions which would be applied together with an AND condition."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")


class HoursOfOperationSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[HoursOfOperationSearchCriteriaDict]]
    and_conditions: NotRequired[list[HoursOfOperationSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
