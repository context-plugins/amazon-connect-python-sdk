from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default import DefaultOrStr


class FontFamily(SdkBaseModel):
    default: Optional[DefaultOrStr] = Field(default=UNSET, alias="Default")
    """The default font family to use in the workspace theme."""


class FontFamilyDict(TypedDict):
    default: NotRequired[DefaultOrStr]
