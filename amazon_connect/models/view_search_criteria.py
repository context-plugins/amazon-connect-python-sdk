from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.view_status_condition import ViewStatusConditionOrStr
from .enums.view_type_condition import ViewTypeConditionOrStr
from .string_condition import StringCondition, StringConditionDict


class ViewSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[ViewSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions to be met, where at least one condition must be satisfied."""

    and_conditions: Optional[list[ViewSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions that must all be satisfied."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")
    view_type_condition: Optional[ViewTypeConditionOrStr] = Field(default=UNSET, alias="ViewTypeCondition")
    """A condition that filters views by their type."""

    view_status_condition: Optional[ViewStatusConditionOrStr] = Field(default=UNSET, alias="ViewStatusCondition")
    """A condition that filters views by their status."""


class ViewSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[ViewSearchCriteriaDict]]
    and_conditions: NotRequired[list[ViewSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
    view_type_condition: NotRequired[ViewTypeConditionOrStr]
    view_status_condition: NotRequired[ViewStatusConditionOrStr]
