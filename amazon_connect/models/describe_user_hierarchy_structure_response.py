from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchy_structure import HierarchyStructure, HierarchyStructureDict


class DescribeUserHierarchyStructureResponse(SdkBaseModel):
    hierarchy_structure: Optional[HierarchyStructure] = Field(default=UNSET, alias="HierarchyStructure")


class DescribeUserHierarchyStructureResponseDict(TypedDict):
    hierarchy_structure: NotRequired[HierarchyStructureDict]
