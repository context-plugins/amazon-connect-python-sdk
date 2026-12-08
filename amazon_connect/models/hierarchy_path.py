from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchy_group_summary import HierarchyGroupSummary, HierarchyGroupSummaryDict


class HierarchyPath(SdkBaseModel):
    level_one: Optional[HierarchyGroupSummary] = Field(default=UNSET, alias="LevelOne")
    level_two: Optional[HierarchyGroupSummary] = Field(default=UNSET, alias="LevelTwo")
    level_three: Optional[HierarchyGroupSummary] = Field(default=UNSET, alias="LevelThree")
    level_four: Optional[HierarchyGroupSummary] = Field(default=UNSET, alias="LevelFour")
    level_five: Optional[HierarchyGroupSummary] = Field(default=UNSET, alias="LevelFive")


class HierarchyPathDict(TypedDict):
    level_one: NotRequired[HierarchyGroupSummaryDict]
    level_two: NotRequired[HierarchyGroupSummaryDict]
    level_three: NotRequired[HierarchyGroupSummaryDict]
    level_four: NotRequired[HierarchyGroupSummaryDict]
    level_five: NotRequired[HierarchyGroupSummaryDict]
