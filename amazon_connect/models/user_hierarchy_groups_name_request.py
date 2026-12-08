from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserHierarchyGroupsNameRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the hierarchy group. Must not be more than 100 characters."""


class UserHierarchyGroupsNameRequestDict(TypedDict):
    name: str
