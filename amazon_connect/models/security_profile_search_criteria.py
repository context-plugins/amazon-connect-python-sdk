from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_condition import StringCondition, StringConditionDict


class SecurityProfileSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[SecurityProfileSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[SecurityProfileSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions which would be applied together with an AND condition."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")


class SecurityProfileSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[SecurityProfileSearchCriteriaDict]]
    and_conditions: NotRequired[list[SecurityProfileSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
