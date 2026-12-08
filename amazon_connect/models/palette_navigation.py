from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PaletteNavigation(SdkBaseModel):
    background: Optional[str] = Field(default=UNSET, alias="Background")
    """The background color of the navigation area."""

    text_background_hover: Optional[str] = Field(default=UNSET, alias="TextBackgroundHover")
    """The background color when hovering over navigation text."""

    text_background_active: Optional[str] = Field(default=UNSET, alias="TextBackgroundActive")
    """The background color for active navigation items."""

    text: Optional[str] = Field(default=UNSET, alias="Text")
    """The text color in the navigation area."""

    text_hover: Optional[str] = Field(default=UNSET, alias="TextHover")
    """The text color when hovering over navigation items."""

    text_active: Optional[str] = Field(default=UNSET, alias="TextActive")
    """The text color for active navigation items."""

    invert_actions_colors: Optional[bool] = Field(default=UNSET, alias="InvertActionsColors")
    """Whether to invert the colors of action buttons in the navigation area."""


class PaletteNavigationDict(TypedDict):
    background: NotRequired[str]
    text_background_hover: NotRequired[str]
    text_background_active: NotRequired[str]
    text: NotRequired[str]
    text_hover: NotRequired[str]
    text_active: NotRequired[str]
    invert_actions_colors: NotRequired[bool]
