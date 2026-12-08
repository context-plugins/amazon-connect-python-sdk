from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_condition import StringCondition, StringConditionDict


class DataTableSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[DataTableSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """The criteria's or conditions."""

    and_conditions: Optional[list[DataTableSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """The criteria's and conditions."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")


class DataTableSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[DataTableSearchCriteriaDict]]
    and_conditions: NotRequired[list[DataTableSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
