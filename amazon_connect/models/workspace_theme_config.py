from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_theme_images import WorkspaceThemeImages, WorkspaceThemeImagesDict
from .workspace_theme_palette import WorkspaceThemePalette, WorkspaceThemePaletteDict
from .workspace_theme_typography import WorkspaceThemeTypography, WorkspaceThemeTypographyDict


class WorkspaceThemeConfig(SdkBaseModel):
    palette: Optional[WorkspaceThemePalette] = Field(default=UNSET, alias="Palette")
    images: Optional[WorkspaceThemeImages] = Field(default=UNSET, alias="Images")
    typography: Optional[WorkspaceThemeTypography] = Field(default=UNSET, alias="Typography")


class WorkspaceThemeConfigDict(TypedDict):
    palette: NotRequired[WorkspaceThemePaletteDict]
    images: NotRequired[WorkspaceThemeImagesDict]
    typography: NotRequired[WorkspaceThemeTypographyDict]
