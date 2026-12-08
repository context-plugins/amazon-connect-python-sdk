from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PalettePrimary(SdkBaseModel):
    default: Optional[str] = Field(default=UNSET, alias="Default")
    """The default primary color used throughout the workspace."""

    active: Optional[str] = Field(default=UNSET, alias="Active")
    """The primary color used for active states."""

    contrast_text: Optional[str] = Field(default=UNSET, alias="ContrastText")
    """The text color that contrasts with the primary color for readability."""


class PalettePrimaryDict(TypedDict):
    default: NotRequired[str]
    active: NotRequired[str]
    contrast_text: NotRequired[str]
