from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_theme_config import WorkspaceThemeConfig, WorkspaceThemeConfigDict


class WorkspaceTheme(SdkBaseModel):
    light: Optional[WorkspaceThemeConfig] = Field(default=UNSET, alias="Light")
    dark: Optional[WorkspaceThemeConfig] = Field(default=UNSET, alias="Dark")


class WorkspaceThemeDict(TypedDict):
    light: NotRequired[WorkspaceThemeConfigDict]
    dark: NotRequired[WorkspaceThemeConfigDict]
