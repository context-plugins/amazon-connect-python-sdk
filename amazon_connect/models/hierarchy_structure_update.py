from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchy_level_update import HierarchyLevelUpdate, HierarchyLevelUpdateDict


class HierarchyStructureUpdate(SdkBaseModel):
    level_one: Optional[HierarchyLevelUpdate] = Field(default=UNSET, alias="LevelOne")
    level_two: Optional[HierarchyLevelUpdate] = Field(default=UNSET, alias="LevelTwo")
    level_three: Optional[HierarchyLevelUpdate] = Field(default=UNSET, alias="LevelThree")
    level_four: Optional[HierarchyLevelUpdate] = Field(default=UNSET, alias="LevelFour")
    level_five: Optional[HierarchyLevelUpdate] = Field(default=UNSET, alias="LevelFive")


class HierarchyStructureUpdateDict(TypedDict):
    level_one: NotRequired[HierarchyLevelUpdateDict]
    level_two: NotRequired[HierarchyLevelUpdateDict]
    level_three: NotRequired[HierarchyLevelUpdateDict]
    level_four: NotRequired[HierarchyLevelUpdateDict]
    level_five: NotRequired[HierarchyLevelUpdateDict]
