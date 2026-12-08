from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchy_group import HierarchyGroup, HierarchyGroupDict


class DescribeUserHierarchyGroupResponse(SdkBaseModel):
    hierarchy_group: Optional[HierarchyGroup] = Field(default=UNSET, alias="HierarchyGroup")


class DescribeUserHierarchyGroupResponseDict(TypedDict):
    hierarchy_group: NotRequired[HierarchyGroupDict]
