from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImagesLogo(SdkBaseModel):
    default: Optional[str] = Field(default=UNSET, alias="Default")
    """The default logo image displayed in the workspace."""

    favicon: Optional[str] = Field(default=UNSET, alias="Favicon")
    """The favicon image displayed in the browser tab."""


class ImagesLogoDict(TypedDict):
    default: NotRequired[str]
    favicon: NotRequired[str]
