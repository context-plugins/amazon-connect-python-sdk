from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .palette_canvas import PaletteCanvas, PaletteCanvasDict
from .palette_header import PaletteHeader, PaletteHeaderDict
from .palette_navigation import PaletteNavigation, PaletteNavigationDict
from .palette_primary import PalettePrimary, PalettePrimaryDict


class WorkspaceThemePalette(SdkBaseModel):
    header: Optional[PaletteHeader] = Field(default=UNSET, alias="Header")
    navigation: Optional[PaletteNavigation] = Field(default=UNSET, alias="Navigation")
    canvas: Optional[PaletteCanvas] = Field(default=UNSET, alias="Canvas")
    primary: Optional[PalettePrimary] = Field(default=UNSET, alias="Primary")


class WorkspaceThemePaletteDict(TypedDict):
    header: NotRequired[PaletteHeaderDict]
    navigation: NotRequired[PaletteNavigationDict]
    canvas: NotRequired[PaletteCanvasDict]
    primary: NotRequired[PalettePrimaryDict]
