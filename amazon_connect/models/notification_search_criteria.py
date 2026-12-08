from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_condition import StringCondition, StringConditionDict


class NotificationSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[NotificationSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions to be met, where at least one condition must be satisfied."""

    and_conditions: Optional[list[NotificationSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions that must all be satisfied."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")


class NotificationSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[NotificationSearchCriteriaDict]]
    and_conditions: NotRequired[list[NotificationSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
