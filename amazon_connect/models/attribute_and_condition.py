from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchy_group_condition import HierarchyGroupCondition, HierarchyGroupConditionDict
from .tag_condition import TagCondition, TagConditionDict


class AttributeAndCondition(SdkBaseModel):
    tag_conditions: Optional[list[TagCondition]] = Field(default=UNSET, alias="TagConditions")
    """A leaf node condition which can be used to specify a tag condition."""

    hierarchy_group_condition: Optional[HierarchyGroupCondition] = Field(default=UNSET, alias="HierarchyGroupCondition")


class AttributeAndConditionDict(TypedDict):
    tag_conditions: NotRequired[list[TagConditionDict]]
    hierarchy_group_condition: NotRequired[HierarchyGroupConditionDict]
