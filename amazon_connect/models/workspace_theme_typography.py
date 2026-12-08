from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .font_family import FontFamily, FontFamilyDict


class WorkspaceThemeTypography(SdkBaseModel):
    font_family: Optional[FontFamily] = Field(default=UNSET, alias="FontFamily")


class WorkspaceThemeTypographyDict(TypedDict):
    font_family: NotRequired[FontFamilyDict]
