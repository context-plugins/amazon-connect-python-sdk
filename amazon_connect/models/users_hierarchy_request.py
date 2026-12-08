from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UsersHierarchyRequest(SdkBaseModel):
    hierarchy_group_id: Optional[str] = Field(default=UNSET, alias="HierarchyGroupId")
    """The identifier of the hierarchy group."""


class UsersHierarchyRequestDict(TypedDict):
    hierarchy_group_id: NotRequired[str]
