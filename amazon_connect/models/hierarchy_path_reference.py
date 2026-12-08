from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchy_group_summary_reference import HierarchyGroupSummaryReference, HierarchyGroupSummaryReferenceDict


class HierarchyPathReference(SdkBaseModel):
    level_one: Optional[HierarchyGroupSummaryReference] = Field(default=UNSET, alias="LevelOne")
    level_two: Optional[HierarchyGroupSummaryReference] = Field(default=UNSET, alias="LevelTwo")
    level_three: Optional[HierarchyGroupSummaryReference] = Field(default=UNSET, alias="LevelThree")
    level_four: Optional[HierarchyGroupSummaryReference] = Field(default=UNSET, alias="LevelFour")
    level_five: Optional[HierarchyGroupSummaryReference] = Field(default=UNSET, alias="LevelFive")


class HierarchyPathReferenceDict(TypedDict):
    level_one: NotRequired[HierarchyGroupSummaryReferenceDict]
    level_two: NotRequired[HierarchyGroupSummaryReferenceDict]
    level_three: NotRequired[HierarchyGroupSummaryReferenceDict]
    level_four: NotRequired[HierarchyGroupSummaryReferenceDict]
    level_five: NotRequired[HierarchyGroupSummaryReferenceDict]
