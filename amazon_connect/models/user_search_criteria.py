from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchy_group_condition import HierarchyGroupCondition, HierarchyGroupConditionDict
from .list_condition import ListCondition, ListConditionDict
from .string_condition import StringCondition, StringConditionDict


class UserSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[UserSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[UserSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions which would be applied together with an AND condition."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")
    list_condition: Optional[ListCondition] = Field(default=UNSET, alias="ListCondition")
    hierarchy_group_condition: Optional[HierarchyGroupCondition] = Field(default=UNSET, alias="HierarchyGroupCondition")


class UserSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[UserSearchCriteriaDict]]
    and_conditions: NotRequired[list[UserSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
    list_condition: NotRequired[ListConditionDict]
    hierarchy_group_condition: NotRequired[HierarchyGroupConditionDict]
