from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_theme import WorkspaceTheme, WorkspaceThemeDict


class WorkspacesRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the workspace. Must be unique within the instance and can contain 1-127 characters."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the workspace. Maximum length is 250 characters."""

    theme: Optional[WorkspaceTheme] = Field(default=UNSET, alias="Theme")
    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The title displayed for the workspace."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class WorkspacesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    theme: NotRequired[WorkspaceThemeDict]
    title: NotRequired[str]
    tags: NotRequired[dict[str, str]]
