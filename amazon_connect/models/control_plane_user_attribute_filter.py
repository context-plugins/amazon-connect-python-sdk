from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_and_condition import AttributeAndCondition, AttributeAndConditionDict
from .hierarchy_group_condition import HierarchyGroupCondition, HierarchyGroupConditionDict
from .tag_condition import TagCondition, TagConditionDict


class ControlPlaneUserAttributeFilter(SdkBaseModel):
    or_conditions: Optional[list[AttributeAndCondition]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_condition: Optional[AttributeAndCondition] = Field(default=UNSET, alias="AndCondition")
    tag_condition: Optional[TagCondition] = Field(default=UNSET, alias="TagCondition")
    hierarchy_group_condition: Optional[HierarchyGroupCondition] = Field(default=UNSET, alias="HierarchyGroupCondition")


class ControlPlaneUserAttributeFilterDict(TypedDict):
    or_conditions: NotRequired[list[AttributeAndConditionDict]]
    and_condition: NotRequired[AttributeAndConditionDict]
    tag_condition: NotRequired[TagConditionDict]
    hierarchy_group_condition: NotRequired[HierarchyGroupConditionDict]
