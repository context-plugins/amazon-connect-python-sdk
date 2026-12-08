from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchy_level import HierarchyLevel, HierarchyLevelDict


class HierarchyStructure(SdkBaseModel):
    level_one: Optional[HierarchyLevel] = Field(default=UNSET, alias="LevelOne")
    level_two: Optional[HierarchyLevel] = Field(default=UNSET, alias="LevelTwo")
    level_three: Optional[HierarchyLevel] = Field(default=UNSET, alias="LevelThree")
    level_four: Optional[HierarchyLevel] = Field(default=UNSET, alias="LevelFour")
    level_five: Optional[HierarchyLevel] = Field(default=UNSET, alias="LevelFive")


class HierarchyStructureDict(TypedDict):
    level_one: NotRequired[HierarchyLevelDict]
    level_two: NotRequired[HierarchyLevelDict]
    level_three: NotRequired[HierarchyLevelDict]
    level_four: NotRequired[HierarchyLevelDict]
    level_five: NotRequired[HierarchyLevelDict]
