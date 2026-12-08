from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HierarchyLevelUpdate(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the user hierarchy level. Must not be more than 50 characters."""


class HierarchyLevelUpdateDict(TypedDict):
    name: str
