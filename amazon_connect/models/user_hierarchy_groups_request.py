from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserHierarchyGroupsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the user hierarchy group. Must not be more than 100 characters."""

    parent_group_id: Optional[str] = Field(default=UNSET, alias="ParentGroupId")
    """The identifier for the parent hierarchy group. The user hierarchy is created at level one if the parent group ID
    is null."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class UserHierarchyGroupsRequestDict(TypedDict):
    name: str
    parent_group_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
