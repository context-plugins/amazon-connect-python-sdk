from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PaletteCanvas(SdkBaseModel):
    container_background: Optional[str] = Field(default=UNSET, alias="ContainerBackground")
    """The background color for container elements."""

    page_background: Optional[str] = Field(default=UNSET, alias="PageBackground")
    """The background color for page elements."""

    active_background: Optional[str] = Field(default=UNSET, alias="ActiveBackground")
    """The background color for active elements."""


class PaletteCanvasDict(TypedDict):
    container_background: NotRequired[str]
    page_background: NotRequired[str]
    active_background: NotRequired[str]
