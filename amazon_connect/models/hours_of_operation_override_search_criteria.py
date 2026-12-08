from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_condition import DateCondition, DateConditionDict
from .string_condition import StringCondition, StringConditionDict


class HoursOfOperationOverrideSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[HoursOfOperationOverrideSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[HoursOfOperationOverrideSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions which would be applied together with an AND condition."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")
    date_condition: Optional[DateCondition] = Field(default=UNSET, alias="DateCondition")


class HoursOfOperationOverrideSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[HoursOfOperationOverrideSearchCriteriaDict]]
    and_conditions: NotRequired[list[HoursOfOperationOverrideSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
    date_condition: NotRequired[DateConditionDict]
