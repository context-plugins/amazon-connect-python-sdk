from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PaletteHeader(SdkBaseModel):
    background: Optional[str] = Field(default=UNSET, alias="Background")
    """The background color of the header."""

    text: Optional[str] = Field(default=UNSET, alias="Text")
    """The text color in the header."""

    text_hover: Optional[str] = Field(default=UNSET, alias="TextHover")
    """The text color when hovering over header elements."""

    invert_actions_colors: Optional[bool] = Field(default=UNSET, alias="InvertActionsColors")
    """Whether to invert the colors of action buttons in the header."""


class PaletteHeaderDict(TypedDict):
    background: NotRequired[str]
    text: NotRequired[str]
    text_hover: NotRequired[str]
    invert_actions_colors: NotRequired[bool]
