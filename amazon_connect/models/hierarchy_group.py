from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .hierarchy_path import HierarchyPath, HierarchyPathDict


class HierarchyGroup(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the hierarchy group."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the hierarchy group."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the hierarchy group."""

    level_id: Optional[str] = Field(default=UNSET, alias="LevelId")
    """The identifier of the level in the hierarchy group."""

    hierarchy_path: Optional[HierarchyPath] = Field(default=UNSET, alias="HierarchyPath")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class HierarchyGroupDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    level_id: NotRequired[str]
    hierarchy_path: NotRequired[HierarchyPathDict]
    tags: NotRequired[dict[str, str]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
