from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .hierarchy_structure_update import HierarchyStructureUpdate, HierarchyStructureUpdateDict


class UserHierarchyStructureRequest(SdkBaseModel):
    hierarchy_structure: HierarchyStructureUpdate = Field(alias="HierarchyStructure")


class UserHierarchyStructureRequestDict(TypedDict):
    hierarchy_structure: HierarchyStructureUpdateDict
