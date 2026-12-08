from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_theme import WorkspaceTheme, WorkspaceThemeDict


class WorkspacesThemeRequest(SdkBaseModel):
    theme: Optional[WorkspaceTheme] = Field(default=UNSET, alias="Theme")


class WorkspacesThemeRequestDict(TypedDict):
    theme: NotRequired[WorkspaceThemeDict]
