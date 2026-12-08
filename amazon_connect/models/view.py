from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_view import StatusViewOrStr
from .enums.type_view import TypeViewOrStr
from .view_content import ViewContent, ViewContentDict


class View(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the view."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the view."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the view."""

    status: Optional[StatusViewOrStr] = Field(default=UNSET, alias="Status")
    """Indicates the view status as either SAVED or PUBLISHED. The PUBLISHED status will initiate validation on the
    content."""

    type_: Optional[TypeViewOrStr] = Field(default=UNSET, alias="Type")
    """The type of the view - CUSTOMER_MANAGED."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the view."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """Current version of the view."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """The description of the version."""

    content: Optional[ViewContent] = Field(default=UNSET, alias="Content")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the view resource (not specific to view version)."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The timestamp of when the view was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """Latest timestamp of the UpdateViewContent or CreateViewVersion operations."""

    view_content_sha256: Optional[str] = Field(default=UNSET, alias="ViewContentSha256")
    """Indicates the checksum value of the latest published view content."""


class ViewDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusViewOrStr]
    type_: NotRequired[TypeViewOrStr]
    description: NotRequired[str]
    version: NotRequired[int]
    version_description: NotRequired[str]
    content: NotRequired[ViewContentDict]
    tags: NotRequired[dict[str, str]]
    created_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    view_content_sha256: NotRequired[str]
