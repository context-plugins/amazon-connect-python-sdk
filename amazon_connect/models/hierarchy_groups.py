from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_hierarchy_group import AgentHierarchyGroup, AgentHierarchyGroupDict


class HierarchyGroups(SdkBaseModel):
    level1: Optional[AgentHierarchyGroup] = Field(default=UNSET, alias="Level1")
    level2: Optional[AgentHierarchyGroup] = Field(default=UNSET, alias="Level2")
    level3: Optional[AgentHierarchyGroup] = Field(default=UNSET, alias="Level3")
    level4: Optional[AgentHierarchyGroup] = Field(default=UNSET, alias="Level4")
    level5: Optional[AgentHierarchyGroup] = Field(default=UNSET, alias="Level5")


class HierarchyGroupsDict(TypedDict):
    level1: NotRequired[AgentHierarchyGroupDict]
    level2: NotRequired[AgentHierarchyGroupDict]
    level3: NotRequired[AgentHierarchyGroupDict]
    level4: NotRequired[AgentHierarchyGroupDict]
    level5: NotRequired[AgentHierarchyGroupDict]
