from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.visibility_amazon_connect_service_workspaces_api import VisibilityAmazonConnectServiceWorkspacesApiOrStr
from .workspace_theme import WorkspaceTheme, WorkspaceThemeDict


class Workspace(SdkBaseModel):
    visibility: Optional[VisibilityAmazonConnectServiceWorkspacesApiOrStr] = Field(default=UNSET, alias="Visibility")
    """Controls who can access the workspace. Valid values are: ALL (all users), ASSIGNED (only assigned users and
    routing profiles), and NONE (not visible)."""

    id: str = Field(alias="Id")
    """The unique identifier of the workspace."""

    name: str = Field(alias="Name")
    """The name of the workspace."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the workspace."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the workspace."""

    theme: Optional[WorkspaceTheme] = Field(default=UNSET, alias="Theme")
    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The title displayed for the workspace."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """The timestamp when the workspace was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where the workspace was last modified."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for the workspace."""


class WorkspaceDict(TypedDict):
    visibility: NotRequired[VisibilityAmazonConnectServiceWorkspacesApiOrStr]
    id: str
    name: str
    arn: str
    description: NotRequired[str]
    theme: NotRequired[WorkspaceThemeDict]
    title: NotRequired[str]
    last_modified_time: RFC3339DateTime
    last_modified_region: NotRequired[str]
    tags: NotRequired[dict[str, str]]
